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

print("Stored records:", vector_store._collection.count())

query = input("\nEnter your question: ")

results = vector_store.similarity_search_with_score(
    query,
    k=4
)

if not results:
    print("No relevant documents found.")
    raise SystemExit #this line to stop the further execution when the result empty

for rank, (document, distance) in enumerate(results, start=1):
    print(f"\nResult {rank}")
    print("Distance:", round(distance, 4))
    print("Source:", document.metadata.get("source"))
    print("Page:", document.metadata.get("page"))
    print("Content:", document.page_content)


#############Session 3 — Generate answers with citations#############
# refer /multi_pdf_rag.py