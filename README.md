# Enterprise Document Q&A Assistant

## Overview

Enterprise Document Q&A Assistant is a Retrieval-Augmented Generation (RAG) application that allows users to ask questions about a collection of PDF documents and receive accurate answers with source citations.

The system ingests PDF documents, extracts content, generates embeddings, stores them in a vector database, retrieves relevant document chunks, and uses a Large Language Model (Llama 3 via Ollama) to generate answers.

---

## Features

- PDF document ingestion
- Text extraction from PDF files
- Document chunking
- Semantic search using embeddings
- Vector storage using ChromaDB
- Question answering using Llama 3
- Source citations for retrieved answers
- REST APIs using FastAPI
- Swagger/OpenAPI documentation

---

## Architecture

```text
                PDF Documents
                      │
                      ▼
             Text Extraction
                 (PyMuPDF)
                      │
                      ▼
                 Chunking
                      │
                      ▼
              Embeddings
      (all-MiniLM-L6-v2)
                      │
                      ▼
                 ChromaDB
                      │
                      ▼
                 Retriever
                      │
                      ▼
               Llama 3
               (Ollama)
                      │
                      ▼
            Answer + Citations
                      │
                      ▼
                  FastAPI
```

---

## Tech Stack

- Python 3.11+
- FastAPI
- PyMuPDF
- Sentence Transformers
- ChromaDB
- Ollama
- Llama 3

---

## Project Structure

```text
app/
├── main.py
├── ingest.py
├── chunker.py
├── embedder.py
├── vector_store.py
├── retriever.py
├── llm.py
├── qa.py
├── models.py
└── load_documents.py

data/
└── pdfs/

README.md
requirements.txt
```

---

## Sample Dataset

The project includes the following sample documents:

- employee_handbook.pdf
- leave_policy.pdf
- security_policy.pdf

---

## Installation

### 1. Clone Repository

```bash
git clone <repository-url>
cd enterprise-doc-assistant
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Install Llama 3

```bash
ollama pull llama3
```

### 4. Load Documents

```bash
python -m app.load_documents
```

### 5. Start Application

```bash
uvicorn app.main:app --reload
```

### 6. Open Swagger UI

```text
http://localhost:8000/docs
```

---

## API Endpoints

### Health Check

**Request**

```http
GET /health
```

**Response**

```json
{
  "status": "UP"
}
```

---

### Ask Question

**Request**

```http
POST /ask
```

```json
{
  "question": "How many casual leaves are allowed?"
}
```

**Response**

```json
{
  "answer": "Employees are entitled to 12 days of casual leave per year.",
  "citations": [
    {
      "source": "leave_policy.pdf",
      "chunk_id": 0
    }
  ]
}
```

---

## Sample Questions

Refer to `SAMPLE_QUESTIONS.txt`

Example questions:

1. How many casual leaves are allowed?
2. How many sick leaves are provided?
3. Can casual leave be carried forward?
4. What is the minimum password length?
5. How often should passwords be changed?
6. Is MFA required?
7. How many work-from-home days are allowed?
8. What are the core working hours?
9. What employee benefits are provided?
10. How should security incidents be reported?

---

## Example Flow

```text
User Question
      │
      ▼
Retrieve Relevant Chunks
      │
      ▼
Generate Answer Using Llama 3
      │
      ▼
Return Answer + Citations
```

---

## Future Enhancements

- PDF upload endpoint
- OCR support for scanned PDFs
- Hybrid Search (Vector + Keyword Search)
- Conversation history
- User authentication
- Docker deployment
- Multi-document citation formatting

---

## Author

Created By Suresh Panada, part of the Enterprise Document Q&A Assistant mini-project.