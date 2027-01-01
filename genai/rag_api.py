
from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field, field_validator
import logging
from pathlib import Path
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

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
    allow_methods=["GET", "POST", "OPTIONS"],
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


# @app.post("/ask")
# def ask(request: QuestionRequest):
#     try:
#         result = ask_question(request.question)
#         return result

#     except Exception:
#         logger.exception("RAG request failed")

#         raise HTTPException(
#             status_code=500,
#             detail="The document Q&A service is temporarily unavailable."
#         )

@app.post("/ask")
async def ask(http_request: Request):
    try:
        payload = await http_request.json()
        request_data = QuestionRequest(**payload)

    except Exception:
        raise HTTPException(
            status_code=422,
            detail="Invalid question request."
        )

    try:
        result = ask_question(request_data.question)
        return result

    except Exception:
        logger.exception("RAG request failed")

        raise HTTPException(
            status_code=500,
            detail="The document Q&A service is temporarily unavailable."
        )

# Serve the React frontend
FRONTEND_DIST = (
    Path(__file__).resolve().parent.parent
    / "frontend"
    / "dist"
)

if FRONTEND_DIST.exists():

    # Serve compiled JS, CSS and other static assets
    app.mount(
        "/assets",
        StaticFiles(directory=FRONTEND_DIST / "assets"),
        name="assets"
    )

    # Serve React application
    @app.get("/")
    async def serve_frontend():
        return FileResponse(FRONTEND_DIST / "index.html")

    # Support frontend routes and page refreshes
    @app.get("/{full_path:path}")
    async def serve_frontend_routes(full_path: str):
        return FileResponse(FRONTEND_DIST / "index.html")