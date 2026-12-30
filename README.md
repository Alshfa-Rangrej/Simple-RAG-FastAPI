# PDF RAG Application using FastAPI

## About Project
A simple Retrieval Augmented Generation (RAG)
application that answers questions from PDF documents.

## Technologies Used
- Python
- FastAPI
- LangChain
- HuggingFace Embeddings
- Google Gemini AI
- PyPDFLoader
- InMemoryVectorStore

## RAG Pipeline
1. Load PDF document.
2. Split text into chunks.
3. Generate embeddings.
4. Store embeddings in vector database.
5. Retrieve relevant chunks.
6. Generate answers using Gemini AI.

## Live Demo on Render

- Frontend: https://frontend-9vmp.onrender.com/
- Backend API: https://rag-project-backend-v1.onrender.com
- Interactive backend API documentation: https://rag-project-backend-v1.onrender.com/docs

The frontend communicates with the backend deployed on Render. The backend may take a short time to respond after it has been idle.

## Run Locally

Install dependencies:

```bash
pip install -r requirements.txt
```

Run FastAPI:

```bash
uvicorn main:app --reload
```

Open API documentation:

http://127.0.0.1:8000/docs