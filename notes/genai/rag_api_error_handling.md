# RAG API Error Handling

## 1. Why is error handling important?

It helps the API respond safely when something goes wrong instead of exposing internal errors to the frontend.

## 2. What is request validation?

It checks whether incoming data follows the expected format and rules before processing it.

## 3. What is a 422 error?

It indicates that the request data failed validation.

## 4. What is a 500 error?

It indicates an unexpected error occurred inside the backend.

## 5. Why use logging?

Logging helps developers investigate backend failures without exposing internal details to users.

## 6. What is the difference between validation and error handling?

Validation checks the incoming request. Error handling manages failures that happen while processing a valid request.
