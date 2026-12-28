1. What is FastAPI?
   it is a framework used to build the api in python, it acts as a bridge to send and reveive the data from python.

2. Why do we need an API for our RAG application?
   api is required for real time uses, it acts as gateway between ui and our rag application backend.

3. What is an API endpoint?
   An API endpoint is a specific URL address where an API receives requests and sends back responses.

4. What is the difference between GET and POST?
   get- a api methind used to fetcht the data
   post- method used to send the data to backend from ui

5. What is Pydantic used for?
   Pydantic is a Python library used to validate, parse, and structure data using standard Python type hints.

6. Why did we move RAG logic into rag_service.py?
   to have a proper strucute, maintain code standard and reusability and flexibility too
7. Why do we return JSON instead of printing the answer?
   json is the std way of returning the answer, it contains the info in key- value(object type) which ui uses to display the info effectively.

8. How does the frontend communicate with the RAG backend?
   using api interface

# interview

1. Why did we move ask_question() into a separate Python file?
   So we can reuse the same RAG logic from different places. Our API can call it now, and another application can reuse it later without rewriting the retrieval and generation code.
   Hide answer
2. What happens when the frontend calls POST /ask?
   FastAPI receives the question, validates it, passes it to our RAG function, and returns the generated answer and sources as JSON.
   Hide answer
3. Why do we use Pydantic?
   It checks whether the incoming request has the expected data. For example, it makes sure the question is present and within the allowed length.
   Hide answer
4. Why do we need a health endpoint?
   It gives us a quick way to check whether our backend is running, without making an actual RAG request or calling the LLM.
   Hide answer
5. Why do we return sources separately from the answer?
   So the frontend can display the answer and the original PDF references separately. It also makes the response easier for another application to use.
   Hide answer

Interview questions — practical scenarios
These are the four questions I want you to practise. I've kept the answers simple and conversational.

1. You have built a RAG application in Python. How would you allow a React frontend to use it?

   I would create API endpoints using FastAPI. The React application would send the user's question to the backend. FastAPI would pass it to my existing RAG function and return the answer and source details as JSON. The frontend can then display the result.
   Hide answer

2. Why would you separate your RAG code from your FastAPI code?

   I don't want all my retrieval and LLM logic inside the API endpoint. I keep that logic in a separate Python file and let FastAPI call it. This makes the code easier to maintain and reuse.
   Hide answer

3. Your API works, but the frontend receives an error when sending an empty question. Is that a problem?

   Not necessarily. We should validate the request before processing it. If the question is empty, FastAPI should return a validation error instead of calling the LLM.
   Hide answer

4. Your RAG API takes a long time to respond. How would you investigate it?

   I would check each step separately: how long retrieval takes, how long the LLM takes to generate the answer, and whether the embedding model is being loaded repeatedly. I would also check the logs and API response time to find where the delay happens.
