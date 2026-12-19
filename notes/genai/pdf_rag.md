1. What is RAG?
   its a architecire that retrieves the relevant information and feed that to llm for response generation

2. Why do we need RAG when we already have an LLM?
   llm knows only what it leanred during training, it lacks to access the live data, company files etc so RAG solves this real time fetaching the data.

3. What is the difference between retrieval and generation?
   retrieval- finding the relevant information from the source
   generation- givng the retreived infomation to the llm for response generation

4. What is context in RAG?
   the addional relevant infomation pulled from the document.

5. What does grounding mean?
   it means instrucing the llm to base its answer on the supplied info rather than inventing facts.

6. Why do we pass retrieved chunks to the LLM?
   We pass retrieved chunks to the LLM to give it the exact facts it needs to answer your question

7. Why do we preserve source and page metadata?
   so that it provides additional details, imroves the understadning and traceability possible.

8. What should the LLM do when the answer isn't available in the document?
   The document does not contain any information about the query.

9. What is the responsibility of ChromaDB?
   stores the chunks and indexing and emedding.

10. What is the responsibility of Groq?
    Groq's main job is to run finished AI models very fast—a step called inference
