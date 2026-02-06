# Enterprise Knowledge Assistant

An Enterprise Knowledge Management System that enables users to ask natural language questions from internal company policy documents using semantic search.

---

## 📌 Problem Statement
Organizations store important information in documents such as HR policies, manuals, and guidelines. Searching these documents manually is time-consuming and inefficient. This project solves that problem by enabling intelligent document-based question answering.

---

## 💡 Solution Overview
The system ingests enterprise policy documents, converts them into vector embeddings, and retrieves the most relevant information based on user queries. A web interface allows users to interact with the system easily.

---

## 🧠 Key Features
- PDF document ingestion
- Text chunking for efficient processing
- Semantic embeddings using Sentence Transformers
- Fast similarity search using FAISS
- Web-based interface using Streamlit
- Transparent, non-hallucinating responses (answers only from documents)

---

## 🛠️ Tech Stack
- **Python**
- **Streamlit** (Web Interface)
- **Sentence Transformers**
- **FAISS** (Vector Database)
- **PyPDF**
- **NumPy**

---

## ⚙️ How It Works
1. Enterprise documents are loaded and split into chunks  
2. Each chunk is converted into vector embeddings  
3. FAISS retrieves the most relevant document sections  
4. The web application displays answers directly from the documents  

---

## ▶️ How to Run Locally
```bash
pip install -r requirements.txt
streamlit run app.py
