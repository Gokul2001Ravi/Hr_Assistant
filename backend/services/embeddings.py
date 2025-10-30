import requests
from backend.core.config import settings
import requests
import time


GEMINI_EMBEDDING_MODEL = "models/gemini-embedding-001"

def get_text_embedding(text: str, retries=3, delay=2):
    """
    Generate an embedding vector for a given text using Gemini Embedding API.
    """
    api_url = f"https://generativelanguage.googleapis.com/v1beta/{GEMINI_EMBEDDING_MODEL}:embedContent"

    headers = {"Content-Type": "application/json"}
    params = {"key": settings.GEMINI_API_KEY}

    payload = {
        "model": GEMINI_EMBEDDING_MODEL,
        "content": {
            "parts": [{"text": text}]
        }
    }

    for attempt in range(retries):
        try:
            response = requests.post(api_url, headers=headers, params=params, json=payload)

            # Handle rate limiting
            if response.status_code == 429:
                print(f"⚠️ Rate limit hit. Retrying in {delay} seconds...")
                time.sleep(delay)
                continue

            response.raise_for_status()
            data = response.json()

            # ✅ Extract embedding
            return data["embedding"]["values"]

        except Exception as e:
            print(f"❌ Attempt {attempt+1} failed: {e}")
            time.sleep(delay)

    print("🚨 Embedding generation failed after all retries.")
    return None