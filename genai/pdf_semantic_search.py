from pypdf import PdfReader
from pathlib import Path

from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter

from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

#load the pdf 
pdf_path = "data/sample_policy.pdf"

reader = PdfReader(pdf_path)
pdf_name = Path(pdf_path).name

# 2. Convert PDF pages into Documents
documents = []

for page_number, page in enumerate(reader.pages, start=1):
    text= page.extract_text()
    if not text or not text.strip():
     continue
    documents.append(Document(page_content=text,metadata={  "source": pdf_name,
                "page": page_number}))
    print("Documents created:", len(documents))

##############Generate embeddings and search##############
# 3. Split documents into chunks
splitter = RecursiveCharacterTextSplitter(chunk_size=500,chunk_overlap=80)
chunks = splitter.split_documents(documents)
if not chunks:
   raise ValueError("No text chunks found in the PDF.")
print("Total chunks:", len(chunks))

## 4. Generate embeddings for chunks
model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
chunk_texts = [chunk.page_content for chunk in chunks]
chunk_embeddings= model.encode(chunk_texts)
print("Chunk embedding shape:", chunk_embeddings.shape)

#######TYPE YOURSELF — Convert a question into an embedding
# 5. User question
query = "How many annual leave days are employees entitled to?"

# 6. Generate query embedding
query_embedding = model.encode([query])
print("Query embedding shape:", query_embedding.shape)

# Notice the [query].

# We pass a list containing one question because the model returns a batch of embeddings. 
# This gives us a two-dimensional array compatible with the similarity function.

######Calculate similarity
# 7. Compare query against all chunk embeddings
similarity_scores = cosine_similarity(query_embedding,chunk_embeddings)[0]
print("\nSimilarity scores:")
for index, score in enumerate(similarity_scores):
     print(f"Chunk {index + 1}: {score:.4f}")


##############Retrieve the top 3 chunks###########
# 8. Get the indices of the 3 highest similarity scores
top_k = min(3,len(chunks))

top_indices = similarity_scores.argsort()[::-1][:top_k]

# 9. Display the most relevant chunks
print("\nMost relevant results:")
for rank, index in enumerate(top_indices,start=1):
   chunk= chunks[index]
   score = similarity_scores[index]
   print(f"\nResult {rank}")
   print(f"Similarity: {score:.4f}")
   print(f"Source: {chunk.metadata['source']}")
   print(f"Page: {chunk.metadata['page']}")
   print("Content:")
   print(chunk.page_content)

# Let's understand the important line:
# similarity_scores.argsort()[::-1][:top_k]


# - argsort() gives indices in ascending score order.
# - [::-1] reverses that order, putting the highest scores first.
# - [:top_k] selects the first three indices.