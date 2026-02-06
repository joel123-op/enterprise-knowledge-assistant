# Enterprise Knowledge Assistant

This project is an Enterprise Knowledge Management System that allows users to ask questions from internal company policy documents.

## Features
- PDF document ingestion
- Text chunking
- Vector embeddings using Sentence Transformers
- Semantic search using FAISS
- Web interface built with Streamlit

## Tech Stack
- Python
- Streamlit
- Sentence Transformers
- FAISS
- PyPDF

## How It Works
1. Enterprise documents are loaded and split into chunks
2. Each chunk is converted into vector embeddings
3. FAISS is used to retrieve relevant document sections
4. The web app displays answers directly from documents

## Run Locally
```bash
pip install -r requirements.txt
streamlit run app.py
