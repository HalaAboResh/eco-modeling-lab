
from pathlib import Path
import pymupdf
import requests
import chromadb
from chromadb.config import Settings

BASE_DIR = Path(__file__).resolve().parent
PAPERS_DIR = BASE_DIR / "papers"
DB_DIR = BASE_DIR / "vector_db"

EMBEDDING_MODEL = "bge-m3"
OLLAMA_URL = "http://127.0.0.1:11434"

# Local vector database
client = chromadb.PersistentClient(
    path=str(DB_DIR),
    settings=Settings(anonymized_telemetry=False)
)

collection = client.get_or_create_collection(
    name="academic_papers",
    embedding_function=None,
    metadata={"hnsw:space": "cosine"}
)


# Read PDF files
def load_papers():
    documents = []

    for pdf_file in sorted(PAPERS_DIR.glob("*.pdf")):

        print(f"Reading: {pdf_file.name}")
        page_count = 0

        with pymupdf.open(pdf_file) as pdf:

            for page_number, page in enumerate(pdf, start=1):

                text = page.get_text()

                if text.strip():
                    documents.append({
                        "source": pdf_file.name,
                        "page": page_number,
                        "text": text
                    })
                    page_count += 1

        print(f"Readable pages: {page_count}")

    return documents


# Split text into smaller chunks
def split_text(text, chunk_size=250, overlap=50):

    words = text.split()
    chunks = []

    for start in range(0, len(words),
                       chunk_size - overlap):

        chunk = words[start:start + chunk_size]

        if chunk:
            chunks.append(" ".join(chunk))

        if start + chunk_size >= len(words):
            break

    return chunks


# Generate embeddings using Ollama
def get_embedding(text):

    response = requests.post(
        f"{OLLAMA_URL}/api/embed",
        json={
            "model": EMBEDDING_MODEL,
            "input": text
        },
        timeout=120
    )

    response.raise_for_status()

    return response.json()["embeddings"][0]


# Store documents in ChromaDB
def ingest_documents():

    documents = load_papers()

    if not documents:
        print("No readable PDF pages found.")
        return

    total_chunks = 0

    for doc in documents:

        chunks = split_text(doc["text"])

        for index, chunk in enumerate(chunks):

            embedding = get_embedding(chunk)

            chunk_id = (
                f"{doc['source']}_"
                f"{doc['page']}_{index}"
            )

            collection.upsert(
                ids=[chunk_id],
                documents=[chunk],
                embeddings=[embedding],
                metadatas=[{
                    "source": doc["source"],
                    "page": doc["page"]
                }]
            )

            total_chunks += 1

            print(f"Stored chunk {total_chunks}")

    print("\nIngestion completed successfully!")
    print(f"Processed pages: {len(documents)}")
    print(f"Processed chunks: {total_chunks}")
    print(f"Database records: {collection.count()}")


if __name__ == "__main__":

    ingest_documents()
