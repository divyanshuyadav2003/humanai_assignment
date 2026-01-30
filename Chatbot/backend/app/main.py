from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.api.index import router as index_router
from app.api.chat import router as chat_router

# -------------------------------------------------
# FastAPI App Initialization
# -------------------------------------------------
app = FastAPI(
    title=settings.API_TITLE,
    version=settings.API_VERSION
)

# -------------------------------------------------
# API Routers
# -------------------------------------------------
app.include_router(index_router)
app.include_router(chat_router)

# -------------------------------------------------
# CORS Configuration (for Streamlit frontend)
# -------------------------------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # tighten later if needed
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -------------------------------------------------
# Root Health Check
# -------------------------------------------------
@app.get("/")
def health_check():
    return {
        "status": "ok",
        "message": "Website Chatbot backend is running"
    }
