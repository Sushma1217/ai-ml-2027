from pathlib import Path
from pypdf import PdfReader 
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

PDF_PATH = "data/sample_policy.pdf"
DB_PATH = "data/chroma_db"

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"
COLLECTION_NAME = "policy_documents"

# - DB_PATH is where ChromaDB will persist its data.
# - COLLECTION_NAME is the name of the logical group of vectors inside the database.
# - MODEL_NAME is the same embedding model you used in previous tasks.
# A collection is similar to a table or a named group of records, although its internal storage is designed for vector search.

##########Configure the embedding model#############
embeddings = HuggingFaceEmbeddings(model_name=MODEL_NAME,model_kwargs={"device":"cpu"})

# You don't need to manually call model.encode() in this task. Chroma's LangChain integration will use the embedding wrapper when storing and searching documents.

##########Create the Chroma vector store#######
vectore_store = Chroma(collection_name=COLLECTION_NAME,embedding_function=embeddings,persist_directory=DB_PATH)


# - collection_name: which collection to use.
# - embedding_function: which model should generate embeddings.
# - persist_directory: where the database should save its data.

# Step 4: Load and split the PDF
reader = PdfReader(PDF_PATH)
pdf_name = Path(PDF_PATH).name

documents=[]
for page_number, page in enumerate(reader.pages, start=1):
    text = page.extract_text()

    if not text or not text.strip():
        continue
    documents.append(Document(page_content = text,metadata= {"source":pdf_name,"page":page_number}))

if not documents:
    raise ValueError("No readable text found in the PDF.")

spitter = RecursiveCharacterTextSplitter(chunk_size = 500,chunk_overlap=80,add_start_index=True)
chunks = spitter.split_documents(documents)
print("Documents:", len(documents))
print("Chunks:", len(chunks))

#########Add chunks to the vector database##############
chunk_ids = [f"{pdf_name}-chunk-{index}" for index in range(len(chunks))]
vectore_store.add_documents(documents=chunks,ids= chunk_ids)
print("Chunks added to ChromaDB:", len(chunks))

# The integration:
# 1. Takes the text from each Document.
# 2. Generates its embedding using your configured model.
# 3. Stores the text, vector and metadata together.
# 4. Associates the record with its ID.
# We use stable IDs so that adding the same chunks again can update those records rather than creating new random IDs.


###########Retrieve data from the persistent database################
query = "is there a name mentioned  lstm_prediction.py"
results = vectore_store.similarity_search(query=query,k=3)
print("\nRetrieved results:")
for index,result in enumerate(results,start=1):
    print(f"\nResult {index}")
    print("Source:", result.metadata["source"])
    print("Page:", result.metadata["page"])
    print("Content:", result.page_content)

#########Prove persistence#############
