Persistence means that data remains available even after the Python program stops.

1.  What is a vector database?
    vector databse stores document chunks, embeddings and metadata so that we can retrieve relevant info wihtout regenerating everything.

2.  Why can't we rely only on Python variables for storing embeddings?
    because every time we need to regenerate it from the beginning so database is required.

3.  What information is stored in a vector database?
    metadata, embeddings and document chunks.

4.  What is ChromaDB?
    a package for vectore database.

5.  What is a collection in ChromaDB?
    collection is similar to the table.

6.  What does persist_directory do?
    that data remains available even after the Python program stops.

7.  Why do we configure an embedding function?
    We configure an embedding function so the system knows how to convert text (or other data like images and code) into numerical vectors that

8.  What happens when we call add_documents()?
    when it is called it converts text chunks into numerical vectors and saves them database so that they can be seached later.

9.  How is similarity_search() different from manually calculating cosine similarity?
    idk

10. What is the difference between cosine similarity and cosine distance?
    cosine similarity- how tow vectors are similar
    cosine distance- how apart two vectors are

        # interview
        1. What is a vector database, and why is it used in RAG?

    MODEL ANSWER
    A vector database stores embeddings along with their corresponding text and metadata. It enables efficient similarity-based retrieval of relevant document chunks for a user query.
    Hide answer

11. What is the difference between a normal database and a vector database?
    MODEL ANSWER
    A traditional database commonly retrieves records using exact values, conditions or structured queries. A vector database supports similarity search over numerical embeddings to find semantically related content.
    Hide answer

12. What is persistence in ChromaDB?
    MODEL ANSWER
    Persistence means the stored vectors, documents and metadata are saved to disk and can be loaded again in a later program execution.
    Hide answer

13. Why does a vector store need an embedding function?
    MODEL ANSWER
    It needs to convert document text and user queries into vectors in the same embedding space so that their similarity can be compared.
    Hide answer

14. What is the purpose of a collection?
    MODEL ANSWER
    A collection is a named group of stored records in ChromaDB. It helps organize documents and their embeddings.
    Hide answer

15. What is the difference between similarity search and similarity search with score?
    MODEL ANSWER
    similarity_search returns the matching Documents. similarity_search_with_score returns each Document along with its distance score.
    Hide answer

16. Why should the embedding model remain consistent between indexing and querying?
    MODEL ANSWER
    The document and query vectors must be generated in a compatible vector space. Changing the model can make comparisons invalid or unreliable.

    Better explanation
    Vector database :
    Stores vectors alongside their corresponding text and metadata for similarity-based retrieval.
    ChromaDB :
    A vector database that supports storing and searching embeddings.
    Collection :
    A named group of records containing documents, embeddings and metadata.
    Embedding function Converts document text and queries into compatible numerical vectors.
    add_documents() :
    Generates embeddings for Documents and stores their text, vectors and metadata.
    similarity_search() :
    Performs vector retrieval through the database instead of requiring you to calculate and rank similarities manually.
    Cosine similarity vs distance :
    Similarity is higher when vectors are closer in direction; cosine distance is lower when vectors are closer.
