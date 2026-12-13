A PDF reader gives you extracted text. A LangChain Document gives that text a standard structure:

- page_content: actual extracted text.
- metadata: source filename, page number and other useful information.

1. What is PDF ingestion?
   pdf ingestion is the end to end process of collecting pdf files, extracting their text, data and formatting it.Include conversion into Documents, chunking, and preparation for retrieval.

2. What does PdfReader do?
   pdf opens the pdf

3. Why do we extract text page by page?
   Page-by-page extraction is especially useful for preserving page references and identifying where retrieved information originated

4. What is the difference between a PDF page and a LangChain Document?
   pdf page- the text, data input basically
   LangChain Document - object contains two info like page_content- actual text and metadata like page number, source, name etc

5. Why do we preserve the original filename and page number?
   because it helps in identifying the source of the text.
6. What happens when a PDF contains scanned images instead of selectable text?
   will return nothing (an empty string) because the file only contains pictures of text, not actual text characters.
7. Why do we split PDF pages before generating embeddings?
   We split PDF pages into smaller chunks before generating embeddings because embedding models have strict token limits and perform best on focused, single-topic text.

8. How do we connect an embedding back to its original PDF page?
   using metadata, The embedding at index i corresponds to chunk i. That chunk retains metadata containing its original PDF filename and page number."

#interview questions

1. What is document ingestion in a RAG application?
   MODEL ANSWER
   Document ingestion is the process of loading source files, extracting their content, preparing that content as Documents, splitting it into chunks and preparing it for indexing and retrieval.
   Hide answer

2. Why is page-level metadata useful when processing PDFs?
   MODEL ANSWER
   It allows the application to trace retrieved chunks back to their original PDF page and provide meaningful source citations.
   Hide answer

3. Can pypdf extract text from every PDF?
   MODEL ANSWER
   No. It can extract selectable text, but scanned pages that contain only images generally require OCR.
   Hide answer

4. Why do we split PDF content into chunks?
   MODEL ANSWER
   Smaller chunks make retrieval more focused, help manage model input limits and allow relevant sections to be supplied to the LLM instead of the entire document.
   Hide answer

5. How do you know which PDF page an embedding belongs to?
   MODEL ANSWER
   Keep the chunk and its metadata together. The embedding at a given index corresponds to the chunk at the same index, whose metadata contains the source and page number.
   Hide answer

6. Does generating embeddings automatically store them in a vector database?
   MODEL ANSWER
   No. Embedding generation creates vectors. A separate indexing or storage step is needed to save vectors, text and metadata in a searchable store.
