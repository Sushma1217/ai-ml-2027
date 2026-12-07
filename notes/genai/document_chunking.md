refer my notes for the explanation

1. What is document chunking?
   it is about breaking the text in the doucment into the smaller pieces for better processing as we can avoid embedding on one large document as one vector, we can send relevant pieces to llm instead of entire doc.

2. Why shouldn't we embed an entire large document as one vector?
   a large document may contain many unrelated topics, so one vector can represent those topics too broadly and make retrieval less precise. Some embedding models also have input-length limits.

3. What is chunk size?
   its the size of the text that each chunk contains

4. What is chunk overlap?
   how much text is repeated bewtween consequtieve chunks, its done to retain the context between the sentences.

5. What happens when chunk size is too small?
   Smaller chunks can improve retrieval precision, but they may lose surrounding context and split related information across multiple chunks.

6. What happens when chunk size is too large?
   more context is retained and less pieces.

7. Difference between fixed-size and recursive chunking.
   foxed- size- text broken into the fied number of chunks
   recursive cunking is about chunking first the paragraphs, then sentences, then words.

   better
   Fixed-size chunking splits text according to a configured size.
   Recursive chunking tries larger structural boundaries, such as paragraphs, before falling back to sentences and smaller units.

8. Why do we generate embeddings for individual chunks?
   so each vector represents single, focused idea rather than a diluted avg of entire document

9. How does chunking improve RAG retrieval?
   Chunking improves RAG retrieval by breaking large documents into smaller, self-contained pieces which enables more focused retrival, not hitting context limits etc.

   # Why do we split documents into chunks before embedding?

   MODEL ANSWER
   Large documents can contain multiple topics. Splitting them into smaller meaningful pieces allows more focused embeddings and more precise retrieval.

10. What is chunk overlap?
    MODEL ANSWER
    Chunk overlap is the repeated portion of text shared between consecutive chunks. It helps preserve context when an idea crosses a chunk boundary.

11. What happens if chunk size is too small?
    MODEL ANSWER
    Chunks may lose important surrounding context, making it harder for the retrieval system or LLM to understand the complete meaning.

12. What happens if chunk size is too large?
    MODEL ANSWER
    A chunk may contain multiple unrelated topics, making retrieval less focused and increasing the amount of irrelevant context sent to the LLM.

13. What is recursive text splitting?
    MODEL ANSWER
    It attempts to split text using larger structural boundaries first, such as paragraphs, then smaller boundaries such as sentences and words, until the chunks fit the configured size.

14. Should every RAG application use the same chunk size?
    MODEL ANSWER
    No. Chunk size and overlap depend on the document structure, embedding model, query patterns and retrieval quality. They should be evaluated for the application.
