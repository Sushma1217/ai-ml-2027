1. What is RAG?
   its a architecire that retrieves the relevant information and feed that to llm for response generation

2. Why do we need RAG when we already have an LLM?
   RAG connects an LLM to external knowledge sources, including internal documents and updated information.

3. What is the difference between retrieval and generation?
   retrieval- finding the relevant information from the source
   generation- givng the retreived infomation to the llm for response generation

4. What is context in RAG?
   it is a Retrieved information supplied to the LLM alongside the user's question.

5. What does grounding mean?
   it means instrucing the llm to base its answer on the supplied info rather than inventing facts.

6. Why do we pass retrieved chunks to the LLM?
   We pass retrieved chunks to the LLM to give it the exact facts it needs to answer your question

7. Why do we preserve source and page metadata?
   so that it provides additional details, imroves the understadning and traceability possible.

8. What should the LLM do when the answer isn't available in the document?
   The document does not contain any information about the query.

9. What is the responsibility of ChromaDB?
   Stores document chunks, their embeddings and metadata, and supports similarity-based retrieval.

10. What is the responsibility of Groq?
    Groq provides infrastructure for running LLM inference. The selected LLM generates the response.
