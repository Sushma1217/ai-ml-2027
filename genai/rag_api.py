
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field, field_validator
import logging

from genai.rag_service import ask_question

logger = logging.getLogger(__name__)

app = FastAPI(
    title="Document Q&A API",
    description="Ask questions about uploaded PDF documents",
    version="1.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)


class QuestionRequest(BaseModel):
    question: str = Field(min_length=3, max_length=500)

    @field_validator("question")
    @classmethod
    def validate_question(cls, value):
        value = value.strip()

        if not value:
            raise ValueError("Question cannot be empty.")

        return value


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.post("/ask")
def ask(request: QuestionRequest):
    try:
        result = ask_question(request.question)
        return result

    except Exception:
        logger.exception("RAG request failed")

        raise HTTPException(
            status_code=500,
            detail="The document Q&A service is temporarily unavailable."
        )
