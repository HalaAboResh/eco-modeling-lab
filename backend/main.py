
from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
import requests

from rag import ask_rag

BASE_DIR = Path(__file__).resolve().parent
PAPERS_DIR = BASE_DIR / "papers"
FRONTEND_DIR = BASE_DIR.parent / "frontend" / "dist"

app = FastAPI(title="LabBiome D106")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["*"]
)


class QuestionRequest(BaseModel):
    question: str


@app.get("/")
def home():
    index_file = FRONTEND_DIR / "index.html"

    if index_file.is_file():
        return FileResponse(index_file)

    return {
        "message": "LabBiome D106 Backend is running"
    }


@app.get("/test-ai")
def test_ai():
    response = requests.post(
        "http://127.0.0.1:11434/api/generate",
        json={
            "model": "qwen2.5:3b",
            "prompt": "Explain RAG in one sentence.",
            "stream": False,
            "options": {
                "num_ctx": 4096,
                "num_predict": 100
            }
        },
        timeout=120
    )

    response.raise_for_status()

    return {
        "answer": response.json()["response"]
    }


@app.post("/ask")
def ask(request: QuestionRequest):

    question = request.question.strip()

    if not question:
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty."
        )

    try:
        return ask_rag(question)

    except requests.exceptions.Timeout:
        raise HTTPException(
            status_code=504,
            detail="The local AI model took too long to respond."
        )

    except requests.exceptions.ConnectionError:
        raise HTTPException(
            status_code=503,
            detail="Cannot connect to Ollama."
        )

    except Exception as error:
        print(f"RAG error: {error}")

        raise HTTPException(
            status_code=500,
            detail="RAG processing failed."
        )


# Academic PDFs
app.mount(
    "/papers",
    StaticFiles(directory=str(PAPERS_DIR)),
    name="papers"
)

# Serve the built React website
if FRONTEND_DIR.is_dir():
    app.mount(
        "/",
        StaticFiles(
            directory=str(FRONTEND_DIR),
            html=True
        ),
        name="frontend"
    )
