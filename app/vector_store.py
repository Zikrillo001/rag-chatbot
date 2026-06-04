import chromadb
from sentence_transformers import SentenceTransformer
from pypdf import PdfReader
import os

model = SentenceTransformer("all-MiniLM-L6-v2")

chroma_client = chromadb.PersistentClient(path="chroma_db")

def extract_text_from_pdf(file_path: str) -> str:
    reader = PdfReader(file_path)
    text = ""
    for page in reader.pages:
        text += page.extract_text() or ""
    return text.strip()

def split_text(text: str, chunk_size: int = 500, overlap: int = 50) -> list[str]:
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]
        if chunk.strip():
            chunks.append(chunk)
        start = end - overlap
    return chunks

def add_document(file_path: str, collection_name: str) -> dict:
    text = extract_text_from_pdf(file_path)
    if not text:
        return {"error": "PDF dan matn olib bo'lmadi"}

    chunks = split_text(text)

    collection = chroma_client.get_or_create_collection(name=collection_name)

    embeddings = model.encode(chunks).tolist()

    ids = [f"{os.path.basename(file_path)}_chunk_{i}" for i in range(len(chunks))]

    collection.add(
        documents=chunks,
        embeddings=embeddings,
        ids=ids
    )

    return {
        "chunks": len(chunks),
        "collection": collection_name
    }

def search_similar(question: str, collection_name: str, n_results: int = 3) -> list[str]:
    try:
        collection = chroma_client.get_collection(name=collection_name)
    except:
        return []

    question_embedding = model.encode([question]).tolist()

    results = collection.query(
        query_embeddings=question_embedding,
        n_results=n_results
    )

    return results["documents"][0] if results["documents"] else []

def get_collections() -> list[str]:
    return [col.name for col in chroma_client.list_collections()]