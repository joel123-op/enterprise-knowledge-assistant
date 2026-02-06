import streamlit as st
from pypdf import PdfReader
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

st.set_page_config(page_title="Enterprise Knowledge Assistant")

st.title("🏢 Enterprise Knowledge Assistant")
st.write("Ask questions from enterprise policy documents")

def load_pdf_text(file_path):
    reader = PdfReader(file_path)
    text = ""
    for page in reader.pages:
        if page.extract_text():
            text += page.extract_text()
    return text

def chunk_text(text, chunk_size=400, overlap=100):
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start = end - overlap
    return chunks

@st.cache_resource
def setup_vector_store():
    text = load_pdf_text("enterprise_policy_sample.pdf")
    chunks = chunk_text(text)

    model = SentenceTransformer("all-MiniLM-L6-v2")
    embeddings = model.encode(chunks)

    dimension = embeddings.shape[1]
    index = faiss.IndexFlatL2(dimension)
    index.add(np.array(embeddings))

    return model, index, chunks

model, index, chunks = setup_vector_store()

def search(query, k=2):
    query_embedding = model.encode([query])
    distances, indices = index.search(np.array(query_embedding), k)
    return [chunks[i] for i in indices[0]]

query = st.text_input("🔍 Enter your question")

if query:
    results = search(query)
    st.subheader("📄 Answer from documents")
    st.write(results[0])
