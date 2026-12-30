# React Frontend Integration with RAG

## 1. What is frontend-backend integration?

It connects the user interface with backend services so users can interact with application functionality.

## 2. What is Fetch API?

Fetch allows JavaScript to send HTTP requests and receive responses from a backend.

## 3. What is JSON?

JSON is a standard format used to exchange data between frontend and backend.

## 4. What is async/await?

It helps handle asynchronous operations such as API requests.

## 5. What is CORS?

CORS controls whether a browser allows a frontend from one origin to access a backend on another origin.

## 6. How does our RAG application work?

1. User enters a question in React.
2. React sends the question to FastAPI.
3. FastAPI calls the RAG service.
4. RAG retrieves relevant document chunks.
5. Groq generates the answer.
6. FastAPI returns the answer and sources.
7. React displays the result.
