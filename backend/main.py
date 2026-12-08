
from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import requests

from rag import ask_rag

BASE_DIR = Path(__file__).resolve().parent
PAPERS_DIR = BASE_DIR / "papers"

app = FastAPI(title="LabBiome D106")

# Allow access to local academic PDFs
app.mount(
    "/papers",
    StaticFiles(directory=str(PAPERS_DIR)),
    name="papers"
)

# Allow the React frontend to access the backend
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


# Check backend status
@app.get("/")
def home():

    return {
        "message": "LabBiome D106 Backend is running"
    }


# Check Ollama connection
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


# Send a question to the RAG engine
@app.post("/ask")
def ask(request: QuestionRequest):

    question = request.question.strip()

    if not question:

        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty."
        )

    try:

        result = ask_rag(question)

        return result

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
            detail="RAG processing failed. Check the terminal."
        )
