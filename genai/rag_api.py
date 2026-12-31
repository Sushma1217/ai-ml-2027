from fastapi import FastAPI 
from pydantic import BaseModel, Field, field_validator
import logging
from fastapi import HTTPException
from genai.rag_service import ask_question
from fastapi.middleware.cors import CORSMiddleware

logger = logging.getLogger(__name__)

app = FastAPI(title="Document Q&A API",description="Ask questions about uploaded PDF documents",version="1.0")

app.add_middleware(CORSMiddleware,allow_origins=["http://localhost:5173"], allow_credentials=True, allow_methods=["GET","POST"],allow_headers=["Content-Type"])

# Setting	Purpose
# allow_origins	Allows your local React application
# allow_credentials	Allows browser credentials when required
# allow_methods	Allows GET and POST requests
# allow_headers	Allows the Content-Type header

class QuestionRequest(BaseModel):
    question: str = Field(min_length=3,max_length=500)
    @field_validator("question")
    @classmethod
    def validate_question(cls,value):
        value = value.strip()
        if not value:
            raise ValueError("Question cannot be empty.")
        return value 


@app.get("/health")
def health_check():
    return {"status":"healthy"}

@app.post("/ask")
def ask(request:QuestionRequest):
    try:
     result = ask_question(request.question)
     return result
    except Exception:
        logger.exception("RAG request failed")

        raise HTTPException(status_code =500,detail="The document Q&A service is temporarily unavailable.")
    

# A. Creating the FastAPI application - app = FastAPI()
# B. Defining the request structure - 
# class QuestionRequest(BaseModel):
#     question: str = Field(
#         min_length=3,
#         max_length=500
#     )
# C. Health endpoint - @app.get("/health")
# D. Ask endpoint - @app.post("/ask")

# Start the API:
import threading
import uvicorn

def run_api():
    uvicorn.run("genai.rag_api:app", host="127.0.0.1",port=8000,log_level="info")

api_thread = threading.Thread(target=run_api, daemon=True)
api_thread.start()

# 6. Test your API
import requests
import time

time.sleep(2)

response = requests.get(
    "http://127.0.0.1:8000/health"
)

print(response.status_code)
print(response.json())


response = requests.post(
    "http://127.0.0.1:8000/ask",
    json={
        "question": "Who approves annual leave?"
    }
)

print("Status:", response.status_code)
print("Response", response.json())

###############test api########
url = "http://127.0.0.1:8000/ask"

# 1. Valid question
response = requests.post(
    url,
    json={"question": "Who approves annual leave?"}
)
print(response.status_code, response.json())

## Empty question
response = requests.post(url, json={"question": ""})
print("Empty question:", response.status_code, response.json())

# 5. Question longer than 500 characters
response = requests.post(
    url,
    json={"question": "a" * 501}
)
print(response.status_code, response.json())