from fastapi import FastAPI 
from pydantic import BaseModel, Field

from genai.rag_service import ask_question

app = FastAPI(title="Document Q&A API",description="Ask questions about uploaded PDF documents",version="1.0")

class QuestionRequests(BaseModel):
    question: str = Field(min_length=3,max_length=500)

@app.get("/health")
def health_checl():
    return {"status":"healthy"}

@app.post("/ask")
def ask(request:QuestionRequests):
    result = ask_question(request.question)
    return result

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
print("Response:", response.json())