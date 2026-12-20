from groq import Groq 
from dotenv import load_dotenv
import os

from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

load_dotenv()

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"
DB_PATH = "data/chroma_db"
COLLECTION_NAME = "policy_documents"


# Step 2: Load the existing vector database
embeddings = HuggingFaceEmbeddings(model_name = MODEL_NAME,model_kwargs={"device":"cpu"})
vector_store = Chroma(collection_name=COLLECTION_NAME,embedding_function = embeddings,persist_directory=DB_PATH)
print("Stored records:", vector_store._collection.count())


#Initialize Groq
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY is missing. Check your .env file.")

client = Groq(api_key=api_key)
MODEL = "openai/gpt-oss-20b"

# Step 4: Retrieve relevant chunks
query = "How many annual leave days are employees entitled to?"
retrieved_docs = vector_store.similarity_search(query=query,k=3)
if not retrieved_docs:
    raise ValueError("No relevant documents were retrieved.")

####Step 5: Build the context
context_parts =[]
for document in retrieved_docs:
    source= document.metadata.get("source","Unknown")
    page = document.metadata.get("page","Unknown")
   
    context_parts.append(
        f"Source: {source}, Page: {page}\n"
        f"Content: {document.page_content}"
    )
    context = "\n\n".join(context_parts)

print("Retrieved context:")
print(context)

# We are combining the retrieved chunks into one string.
# Why?
# The LLM accepts messages containing text. It doesn't automatically know about your ChromaDB collection.
# We must explicitly pass the retrieved content.

###########Session 3 — Generate the answer using Groqz#############

#Create the prompt
system_prompt = """
You are a document question-answering assistant.

Answer the user's question using only the supplied context.

Rules:
1. Do not use outside knowledge.
2. Do not invent facts.
3. If the answer is not present in the context,
   clearly say that the document does not contain the answer.
4. Keep the answer concise.
5. Mention the source filename and page number when possible.
"""

#################Step 7: Send the context and question to Groq##############
response = client.chat.completions.create(
    model=MODEL,
    messages=[{"role":"system", "content": system_prompt},
              {
    "role": "user",
    "content": f"""
Retrieved context:
{context}

User question:
{query}

Answer using only the retrieved context.
"""
}],
    temperature=0.2,
    max_completion_tokens=500
)
answer = response.choices[0].message.content
if not answer:
    print("The model returned an empty response.")
else:
    print(answer)
print("\nQuestion:")
print(query)

print("\nAnswer:")
print(answer)

# Understand the important pieces:
# - system: tells the model how it should behave.
# - user: contains the retrieved context and the question.
# - temperature=0.2: encourages more consistent, less varied responses.
# - max_completion_tokens=500: limits the response length.
# - response.choices[0].message.content: extracts the generated answer.