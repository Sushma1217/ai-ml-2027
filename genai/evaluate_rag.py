from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"
DB_PATH = "data/chroma_db"
COLLECTION_NAME = "policy_documents"

embeddings = HuggingFaceEmbeddings(model_name = MODEL_NAME, model_kwargs={"device": "cpu"})
vector_store = Chroma(collection_name = COLLECTION_NAME, embedding_function=embeddings,persist_directory=DB_PATH)
print("Stored records:", vector_store._collection.count())  

test_questions = [
    "How many annual leave days are employees entitled to?",
    "Who is responsible for approving leave requests?",
    "Can unused leave be carried forward?",
    "What is the company's maternity leave policy?"
]

###########Step 3: Retrieve results for every question###############
for question in test_questions:
    print("\n" + "=" * 60)
    print("Question:", question)
    results = vector_store.similarity_search_with_score(
        query=question,
        k=3
    )
    if not results:
        print("No results found")
        continue

    for rank,(document,distance) in enumerate(results,start=1):
        print(f"\nResult {rank}")
        print("Distance:", round(distance, 4))
        print("Source:", document.metadata.get("source"))
        print("Page:", document.metadata.get("page"))
        print("Content:", document.page_content[:300])

#Earlier, you used similarity_search().
# Now you're using similarity_search_with_score().
# The difference:
# - similarity_search() returns Documents.
# - similarity_search_with_score() returns Documents and their distance scores.

########Session 3 — Improve source citations in RAG##############
#in pdf_rag_citations


