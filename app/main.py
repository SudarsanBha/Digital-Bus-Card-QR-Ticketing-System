from fastapi import FastAPI

from app.core.config import settings

app = FastAPI(
    title=settings.app_name,
    description="A QR-based digital public transport ticketing API.",
    version="0.1.0"
)

@app.get("/")
def root():
    return{
        "message": f"Welcome to {settings.app_name}",
        "status": "running",
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "digital-bus-card-api",
    }
