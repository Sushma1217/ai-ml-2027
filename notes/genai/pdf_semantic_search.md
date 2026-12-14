1. What is semantic search?
   the process of comparing the user's input against embedding to find the most relevant content is called semantic search.

2. How is semantic search different from keyword search?
   keyword search looks for matching words. Semantic search looks for matching meaning.

3. What is cosine similarity?
   a metrich of finding the similary between two vectors by checking the angle between them.

4. Why do we convert the user question into an embedding?
   To represent the question as a vector in the same embedding space as the document chunks, so we can compare their meaning.

5. How do we compare one query embedding against multiple chunk embeddings?
   Calculate cosine similarity between the query vector and each chunk vector, then rank the chunks by score.

6. What does argsort()[::-1][:top_k] do?
   argsort()- sorts the indices in ascending order.
   [::-1] - reverse the row
   [:top_k]- find the top k numbers

7. Why do we retain the original chunks alongside their embeddings?
   because emdeddings are the numbers so we need the original chunks to know the content

8. Does a high similarity score guarantee that the chunk answers the question?
   no

# interview questions

1. What is semantic search?
   MODEL ANSWER
   Semantic search retrieves information based on meaning rather than relying only on exact keyword matches. It commonly uses embeddings and similarity calculations.
   Hide answer

2. Why do we generate an embedding for the user's query?
   MODEL ANSWER
   To represent the query in the same vector space as the document chunks, allowing us to compare their semantic similarity.
   Hide answer

3. What is cosine similarity used for in RAG?
   MODEL ANSWER
   It measures the similarity between a query vector and document chunk vectors, helping rank the most relevant chunks for retrieval.
   Hide answer

4. Why do we use top-k retrieval?
   MODEL ANSWER
   It limits retrieval to the highest-ranked chunks so the application can provide a focused set of relevant context to the LLM.
   Hide answer

5. Why must we retain metadata after retrieval?
   MODEL ANSWER
   Metadata lets us identify the original document and page, enabling source attribution and citations in the final answer.
   Hide answer

6. Does semantic search itself generate an answer?
   MODEL ANSWER
   No. Semantic search retrieves relevant content. An LLM can use that retrieved content to generate a natural-language answer in the next RAG step.
