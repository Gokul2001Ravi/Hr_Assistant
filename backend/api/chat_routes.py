from fastapi import APIRouter
from pydantic import BaseModel
from backend.services.rag_pipeline import rag_query


class ChatRequest(BaseModel):
    query: str

router = APIRouter()

@router.post("/chat")
def chat_endpoint(request: ChatRequest):
    """
    Handle user chat queries using RAG pipeline
    """
    query = request.query
    response = rag_query(query)
    return {"response": response}
