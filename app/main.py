from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from app.vector_store import add_document, search_similar, get_collections
from app.ai_service import generate_answer
import os
import shutil

app = FastAPI(title="RAG Chatbot")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

class ChatRequest(BaseModel):
    question: str
    collection_name: str = "default"

@app.get("/")
def root():
    return {"message": "RAG Chatbot ishlayapti"}

@app.post("/upload")
async def upload_document(
    file: UploadFile = File(...),
    collection_name: str = "default"
):
    if not file.filename.endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Faqat PDF qabul qilinadi")

    file_path = f"{UPLOAD_DIR}/{file.filename}"
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    result = add_document(file_path, collection_name)

    return {
        "filename": file.filename,
        "collection": collection_name,
        "chunks_added": result.get("chunks", 0),
        "message": "Hujjat muvaffaqiyatli indekslandi"
    }

@app.post("/chat")
async def chat(request: ChatRequest):
    similar_chunks = search_similar(request.question, request.collection_name)

    if not similar_chunks:
        raise HTTPException(
            status_code=404,
            detail="Bu kolleksiyada hujjat topilmadi. Avval PDF yuklang."
        )

    answer = generate_answer(request.question, similar_chunks)

    return {
        "question": request.question,
        "answer": answer,
        "collection": request.collection_name,
        "sources_used": len(similar_chunks)
    }

@app.get("/collections")
async def list_collections():
    return {"collections": get_collections()}