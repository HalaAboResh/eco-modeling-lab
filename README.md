
# LabBiome D106 – Eco Modeling Lab

## Project Overview

LabBiome D106 is a local AI-powered academic research assistant based on Retrieval-Augmented Generation (RAG).

The system retrieves relevant information from academic papers, generates answers, displays academic sources and PDF page numbers, and measures response time.

After the initial installation and model downloads, the system can operate locally without an internet connection.

## Technologies

- React and Vite
- Python and FastAPI
- Ollama
- Qwen 2.5 (3B)
- BGE-M3
- ChromaDB
- PyMuPDF

## Prerequisites

Install the following software:

- Git: https://git-scm.com/
- Python 3.12 or 3.13: https://www.python.org/
- Node.js 22.12 or newer: https://nodejs.org/
- Ollama: https://ollama.com/

An internet connection is required for the initial setup.

## 1. Clone the Repository

```bash
git clone https://github.com/HalaAboResh/eco-modeling-lab.git
cd eco-modeling-lab
```

## 2. Download the AI Models

Start Ollama and run:

```bash
ollama pull qwen2.5:3b
ollama pull bge-m3
```

Verify the installation:

```bash
ollama list
```

Keep Ollama running while using the system.

## 3. Download the Academic Papers

Download the following five academic papers and save them inside `backend/papers/`.

Use the exact filenames listed below.

| Academic Paper | Download Source | Required Filename |
|---|---|---|
| Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks | [arXiv](https://arxiv.org/abs/2005.11401v4) | `2005.11401v4.pdf` |
| Anomaly Detection: A Survey | [ETH Zurich](https://vs.inf.ethz.ch/edu/HS2011/CPS/papers/chandola09_anomaly-detection-survey.pdf) | `anomaly.pdf` |
| Indirect Health Effects of Relative Humidity in Indoor Environments | [PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC1474709/) | `envhper00436-0331.pdf` |
| The National Human Activity Pattern Survey (NHAPS) | [eScholarship](https://escholarship.org/uc/item/1zg3q68x) | `eScholarship UC item 1zg3q68x.pdf` |
| DeepLog: Anomaly Detection and Diagnosis from System Logs through Deep Learning | [University of Utah](https://www.flux.utah.edu/paper/du-ccs17/) | `paper.pdf` |

PDF files are excluded from the Git repository.

Download the papers from their respective sources before initializing the vector database.

## 4. Backend Installation

Open a terminal in the project directory:

```bash
cd backend
python -m venv .venv
```

On Windows PowerShell:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

On Linux or macOS:

```bash
./.venv/bin/python -m pip install -r requirements.txt
```

## 5. Initialize the Vector Database

Make sure Ollama is running and all five PDF files are available inside the papers directory.

On Windows:

```powershell
.\.venv\Scripts\python.exe ingest.py
```

On Linux or macOS:

```bash
./.venv/bin/python ingest.py
```

This process extracts academic text, splits it into chunks, generates embeddings, and stores them in a local ChromaDB database.

Wait until the ingestion process completes successfully and the database contains records before starting the backend.

## 6. Start the Backend

On Windows:

```powershell
.\.venv\Scripts\python.exe -m uvicorn main:app --host 127.0.0.1 --port 8000
```

On Linux or macOS:

```bash
./.venv/bin/python -m uvicorn main:app --host 127.0.0.1 --port 8000
```

Backend URL:

http://127.0.0.1:8000

API documentation:

http://127.0.0.1:8000/docs

Keep the backend terminal running.

## 7. Start the Frontend

Open a second terminal in the project directory:

```bash
cd frontend
npm install
npm run dev
```

If PowerShell blocks npm, use:

```powershell
npm.cmd install
npm.cmd run dev
```

Open the application:

http://localhost:5173

## 8. Optional: Run as a Unified Website

To serve the frontend directly through FastAPI:

```bash
cd frontend
npm run build
```

Restart the backend after the build finishes.

Open:

http://127.0.0.1:8000

## 9. Example Questions

- What is anomaly detection?
- How does indoor humidity affect human health?
- What is Retrieval-Augmented Generation?
- How can system logs be used to identify anomalies?

## 10. Offline Operation

After downloading the dependencies, academic papers, and AI models, and initializing the vector database, the RAG system can operate locally without an internet connection.

No external AI API or cloud service is required.

Ollama and the backend must remain running during operation.

## 11. Remote Demonstration

An optional temporary ngrok tunnel can be used for an authorized remote demonstration.

Remote access requires an internet connection and an active host computer.

The remote tunnel is not required for local operation.

## 12. Privacy and Security

Academic PDFs, local datasets, credentials, environment files, and generated vector databases are excluded from the repository.

Only authorized academic materials should be used or shared.

## 13. Troubleshooting

- If Ollama is unavailable, start the Ollama application.
- If the vector database is missing, run the ingestion script before starting the backend.
- If no academic sources are found, check the PDF filenames and ingestion results.
- If the frontend cannot connect, verify that FastAPI is running on port 8000.
- If the built website is unavailable, rebuild the frontend and restart the backend.

## Developed By

Team BioPredictors

LabBiome D106 – Eco Modeling Lab
