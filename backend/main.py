# backend/main.py

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi import Request

app = FastAPI(title="HR Assistant Chatbot")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # or ["http://127.0.0.1:8000"]
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Serve static files (CSS, JS)
app.mount("/static", StaticFiles(directory="frontend/static"), name="static")

# Setup Jinja2 templates (HTML)
templates = Jinja2Templates(directory="frontend/templates")

@app.get("/")
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

from backend.api import chat_routes, employee_routes

# Include API routes
app.include_router(chat_routes.router)
app.include_router(employee_routes.router)


from backend.core.config import settings

@app.get("/config")
async def get_config():
    return {
        "project": settings.PROJECT_NAME,
        "environment": settings.ENVIRONMENT,
        "gemini_key_exists": bool(settings.GEMINI_API_KEY)
    }



#uvicorn backend.main:app --reload