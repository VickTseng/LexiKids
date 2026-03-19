from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api import character
from app.core.config import settings

app = FastAPI(title=settings.PROJECT_NAME)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(character.router, prefix="/api", tags=["character"])


@app.get("/")
def root():
    return {"message": "生字學習系統 API", "docs": "/docs"}
