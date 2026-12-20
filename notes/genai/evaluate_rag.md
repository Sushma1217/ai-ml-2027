1. Why do we need to evaluate a RAG application?
   to check the relevance, correctness of the llm generated response

2. What is retrieval relevance?
   how the retrieved chunks are relevant to the question.

3. What is faithfulness?
   Whether the answer is supported by retrieved context.
4. What is answer relevance?
   how the generated answer whether actually addresss the question
5. Why can a high similarity score still return an incorrect result?
6. What is the purpose of similarity_search_with_score()?
   similarity_search_with_score() it gives the distance score with the docs.

7. What happens when top-k is too small or too large?
   too small k - we might miss important info
   too large- we might send unncesesary or unrelated content to the llm
8. Why should citations come from document metadata?
   llm can produces the incorrect number even if gets metadata so the better approcah is to pass from the document metadata

9. What is prompt injection through retrieved documents?
   a protection given to the llm to not treat the content in the document as the instructions.

10. Why should retrieved document content be treated as untrusted data?
    A document might contain text that looks like an instruction to the LLM. The LLM should treat that text as document content, not as a new instruction that overrides the system prompt.

# interview

1. What are the main components of RAG evaluation?
   MODEL ANSWER
   Common dimensions include retrieval relevance, answer faithfulness to retrieved context, and answer relevance to the user's question.
   Hide answer
2. What is faithfulness in RAG?
   MODEL ANSWER
   Faithfulness measures whether the generated answer is supported by the retrieved context rather than containing unsupported claims.
   Hide answer
3. Does a high similarity score guarantee a correct answer?
   MODEL ANSWER
   No. Similarity measures vector closeness, not whether the retrieved chunk contains the exact answer.
   Hide answer
4. What is top-k retrieval?
   MODEL ANSWER
   It retrieves the k highest-ranked matching chunks. The value of k affects how much context is supplied to the LLM.
   Hide answer
5. Why should source citations be linked to metadata?
   MODEL ANSWER
   Metadata is the stored provenance of a chunk. Using it to map citations back to the original document and page makes references traceable.
   Hide answer
6. What is prompt injection in RAG?
   MODEL ANSWER
   It occurs when retrieved content contains instructions designed to manipulate the LLM. The application should treat retrieved content as untrusted data and prevent it from overriding system instructions.
   Hide answer
7. Can prompt instructions alone guarantee a hallucination-free RAG system?
   MODEL ANSWER
   No. Prompting helps, but retrieval evaluation, answer validation, source verification and appropriate fallback behaviour are also needed.
