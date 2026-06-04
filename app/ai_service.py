from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def generate_answer(question: str, context_chunks: list[str]) -> str:
    context = "\n\n".join(context_chunks)
    
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": """Sen hujjatlar asosida savollarga javob beruvchi yordamchisan.
Faqat berilgan kontekst asosida javob ber.
Agar javob kontekstda bo'lmasa — 'Bu haqida hujjatda ma'lumot yo'q' de.
O'zbek tilida javob ber."""
            },
            {
                "role": "user",
                "content": f"""Kontekst:
{context}

Savol: {question}"""
            }
        ]
    )
    
    return response.choices[0].message.content