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

questions = [
    "How many annual leave days are allowed?",
    "Who approves leave requests?",
    "What is the company's policy for maternity leave?",
]

for query in questions:
    print("\nQuestion:", query)

    results = vector_store.similarity_search_with_score(
        query,
        k=3
    )

    for rank, (document, distance) in enumerate(results, start=1):
        print(f"\nResult {rank}")
        print("Distance:", round(distance, 4))
        print("Source:", document.metadata.get("source"))
        print("Page:", document.metadata.get("page"))
        print("Content:", document.page_content[:250])

# similarity_search_with_score(query, k=3)
# It returns two things:
# - The document chunk that matched your question.
# - A distance score indicating how close the match is.