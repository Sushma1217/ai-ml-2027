from fastapi.testclient import TestClient 
from genai.rag_api import app 

client = TestClient(app)

def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code ==200
    assert response.json() == {"status":"healthy"}

def test_valid_question(monkeypatch):
   def fake_ask_question(query):
        return {
            "answer": "The manager approves annual leave.",
            "sources": [
                {
                    "source_id": "S1",
                    "filename": "leave_policy.pdf",
                    "page": 1
                }
            ]
        }
   monkeypatch.setattr("genai.rag_api.ask_question",fake_ask_question)
   response = client.post("/ask",
        json={"question": "Who approves annual leave?"})
   assert response.status_code ==200
   assert "answer" in response.json()
   assert "sources" in response.json()

   def test_empty_question():
       response = client.post("/ask",json={"question":""})
   def test_short_question():
    response = client.post(
        "/ask",
        json={"question": "Hi"}
    )

    assert response.status_code == 422


    def test_long_question():
        response = client.post(
            "/ask",
            json={"question": "a" * 501}
        )

    assert response.status_code == 422

def test_backend_failure(monkeypatch):
 def fake_failure(query):
    raise RuntimeError("Database connection failed")
 monkeypatch.setattr("genai.rag_api.ask_question",fake_failure)
 response = client.post(
        "/ask",
        json={"question": "Who approves annual leave?"}
    )

 assert response.status_code == 500
 assert response.json()["detail"] == (
        "The document Q&A service is temporarily unavailable."
    )

# TestClient(app)	Creates a test client for your FastAPI application.
# client.post()	Sends a POST request to your endpoint.
# assert	Checks whether the actual result matches our expectation.
# monkeypatch	Temporarily replaces a real function with a test function.
# fake_ask_question()	Simulates a successful RAG response without calling Groq.