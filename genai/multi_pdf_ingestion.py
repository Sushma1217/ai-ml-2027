from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader

PDF_FOLDER = Path("data/pdfs")
all_documents = []
pdf_files = sorted(PDF_FOLDER.glob("*.pdf"))

if not pdf_files:
    raise ValueError("No PDF files found in data/pdfs")

for pdf_path in pdf_files:
    print(f"Loading: {pdf_path.name}")
    loader = PyPDFLoader(str(pdf_path))
    documents = loader.load()
    for document in documents:
        document.metadata["source"] = pdf_path.name
        # PyPDFLoader page numbers start from 0.
        # Convert them to human-readable page numbers.
        document.metadata["page"]= int(document.metadata.get("page",0))+1
    all_documents.extend(documents)
print("Total PDFs:", len(pdf_files))
print("Total pages:", len(all_documents))


# Code	What it does
# "Path(""data/pdfs"")"	Points to your PDF folder
# "glob(""*.pdf"")"	Finds all PDF files
# PyPDFLoader()	Loads one PDF
# loader.load()	Extracts individual pages
# "metadata[""source""]"	Stores the original PDF filename
# "metadata[""page""]"	Stores the human-readable page number
# all_documents.extend()	Adds pages from each PDF to one list
# Important: all_documents contains pages from all PDFs. It does not contain chunks yet.


4. #############Split documents into chunks############
from langchain_text_splitters import RecursiveCharacterTextSplitter

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)

chunks = text_splitter.split_documents(all_documents)

print("Total chunks:", len(chunks))

for index, chunk in enumerate(chunks[:3]):
    print(f"\nChunk {index + 1}")
    print("Source:", chunk.metadata["source"])
    print("Page:", chunk.metadata["page"])
    print("Content:", chunk.page_content[:200])


# - chunk_size=500: Each chunk contains approximately 500 characters.
# - chunk_overlap=100: The next chunk shares some text with the previous chunk.
# - split_documents(): Splits the pages while carrying their metadata forward.


#############Store chunks in ChromaDB##############
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"
DB_PATH = "data/chroma_db"
COLLECTION_NAME = "multi_policy_documents"

embeddings = HuggingFaceEmbeddings(
    model_name=MODEL_NAME,
    model_kwargs={"device": "cpu"}
)

vector_store = Chroma(
    collection_name=COLLECTION_NAME,
    embedding_function=embeddings,
    persist_directory=DB_PATH
)

# Give every chunk a stable ID so rerunning the script
# updates existing chunks instead of adding duplicates.
chunk_ids = []

for index, chunk in enumerate(chunks):
    source = chunk.metadata["source"]
    page = chunk.metadata["page"]

    chunk.metadata["chunk_index"] = index

    chunk_ids.append(f"{source}_{page}_{index}")

vector_store.add_documents(
    documents=chunks,
    ids=chunk_ids
)

print("Stored records:", vector_store._collection.count())

# Your earlier policy_documents collection is our single-PDF learning work. We're creating multi_policy_documents to keep the new exercise separate and avoid disturbing the existing data.

# Stable IDs also help prevent duplicate records when you rerun this script with unchanged input documents.