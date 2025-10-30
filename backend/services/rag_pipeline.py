from backend.services.vector_store import query_employee_embeddings
from backend.core.config import settings
import requests

# ✅ Gemini 2.5 Flash model
GEMINI_GENERATION_MODEL = "models/gemini-2.5-flash"

def generate_rag_response(query: str, retrieved_employees: list):
    """
    Generate a natural language response using Gemini 2.5 Flash
    based on user query and retrieved employees.
    """

    # 1️⃣ Build prompt with retrieved employee info
    employee_text = "\n".join([
        f"{emp['name']} - skills: {emp['skills']}, projects: {emp['projects']}, "
        f"experience: {emp['experience_years']} years, availability: {emp['availability']}"
        for emp in retrieved_employees
    ])

    user_prompt = (
        f"User query: {query}\n\n"
        f"Here are the relevant employees:\n{employee_text}\n\n"
        f"Answer in a helpful, concise, and natural way. "
        f"Suggest the best candidates for the query."
    )

    # 2️⃣ Gemini 2.5 Flash API endpoint and headers
    api_url = f"https://generativelanguage.googleapis.com/v1beta/{GEMINI_GENERATION_MODEL}:generateContent"
    headers = {"Content-Type": "application/json"}
    params = {"key": settings.GEMINI_API_KEY}

    # ✅ 3️⃣ New request format for Gemini 2.x
    payload = {
        "contents": [
            {"role": "user", "parts": [{"text": user_prompt}]}
        ],
        "generationConfig": {
            "temperature": 0.3,
            "maxOutputTokens": 500
        }
    }

    # 4️⃣ Send request
    response = requests.post(api_url, headers=headers, params=params, json=payload)
    response.raise_for_status()
    data = response.json()

    # 5️⃣ Extract generated text safely
    try:
        return data["candidates"][0]["content"]["parts"][0]["text"]
    except Exception:
        return "⚠️ Could not parse Gemini response properly."


def rag_query(query: str, top_k: int = 3):
    """
    Full RAG flow: vector retrieval + Gemini generation.
    """
    retrieved = query_employee_embeddings(query, top_k)
    if not retrieved:
        return "Sorry, no matching employees found."

    answer = generate_rag_response(query, retrieved)
    return answer



# When user sends a query → call rag_query(query)

# RAG pipeline will:

# Retrieve relevant employees (vector search)

# Augment the query with retrieved data (prompt construction)

# Generate natural response via Gemini

# Send the response back to frontend
