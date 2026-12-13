1. What is semantic search?
   the process of comparing the user's input against embedding to find the most relevant content is called semantic search.

2. How is semantic search different from keyword search?
   keyword search looks for matching words. Semantic search looks for matching meaning.

3. What is cosine similarity?
   a metrich of finding the similary between two vectors by checking the angle between them.

4. Why do we convert the user question into an embedding?
   by chunking and using similary metrics.

5. How do we compare one query embedding against multiple chunk embeddings?
   by measuring the angle between them using similarity metrics

6. What does argsort()[::-1][:top_k] do?
   argsort()- sorts the indices in ascending order.
   [::-1] - reverse the row
   [:top_k]- find the top k numbers

7. Why do we retain the original chunks alongside their embeddings?
   because emdeddings are the numbers so we need the original chunks to know the content

8. Does a high similarity score guarantee that the chunk answers the question?
   no
