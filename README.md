# RAG Chatbot

FastAPI + ChromaDB + Groq (Llama 3.3) bilan qurilgan RAG chatbot.
PDF hujjat yuklang va u haqida savol bering.

## RAG nima?

Retrieval Augmented Generation — AI faqat o'z bilimidan emas,
sizning hujjatlaringizdan javob beradi.
PDF → bo'laklarga bo'linadi → vektorga aylanadi → ChromaDB da saqlanadi
Savol → vektorga aylanadi → eng yaqin bo'laklar topiladi → AI javob beradi

## Texnologiyalar

- Python 3.11
- FastAPI
- ChromaDB (vector database)
- Sentence Transformers (embedding)
- Groq API (Llama 3.3-70b)
- Docker

## Ishga tushirish

### Docker orqali

```bash
git clone https://github.com/Zikrillo001/rag-chatbot.git
cd rag-chatbot
cp .env.example .env
# .env ga GROQ_API_KEY ni kiriting
docker-compose up --build
```

### Local

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## API Endpointlar

| Method | Endpoint | Tavsif |
|--------|----------|--------|
| POST | /upload | PDF hujjat yuklash |
| POST | /chat | Savol berish |
| GET | /collections | Kolleksiyalar ro'yxati |

## Ishlatish

### 1. PDF yuklang

POST /upload
collection_name: "my_docs"

### 2. Savol bering
```json
POST /chat
{
  "question": "Bu hujjat nima haqida?",
  "collection_name": "my_docs"
}
```

## Swagger UI

http://localhost:8002/docs

