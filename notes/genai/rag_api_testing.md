# RAG API Testing

## 1. What is automated API testing?

It checks API behaviour automatically using code instead of manually sending requests.

## 2. What is TestClient?

FastAPI TestClient allows us to test API endpoints directly without starting a separate server.

## 3. What is an assertion?

An assertion checks whether the actual result matches the expected result.

## 4. What is mocking?

Mocking means replacing a real dependency with a fake implementation during testing.

## 5. Why mock the LLM call?

It avoids unnecessary API calls, saves cost, and makes tests faster.

## 6. What should we test in a RAG API?

- Health endpoint
- Valid questions
- Invalid questions
- Empty questions
- Backend failures
- Expected response structure

# Interview practice — practical scenarios

1. Your RAG API works manually, but after a code change, some requests start failing. How would you prevent this?

Sample answer:

"I would write automated tests for the important API scenarios. Whenever I change the code, I can run those tests again to check whether existing functionality is still working."

2. Your automated tests are consuming too many LLM API credits. What would you do?

Sample answer:

"I would mock the LLM call during normal API testing. This lets me test the API behaviour without making an actual LLM request every time."

3. Your API returns HTTP 200, but the frontend doesn't display the answer. What would you check?

Sample answer:

"I would check the response body and verify whether the expected fields are present. A successful status code doesn't always mean the response has the data the frontend expects."
