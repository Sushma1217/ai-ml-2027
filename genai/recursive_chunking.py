from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document

text = """
Annual Leave Policy

Employees are entitled to 20 days of annual leave every year.
Employees must submit leave requests through the HR portal.

Approval Process

Managers are responsible for approving leave requests.
Employees should submit their requests at least one week in advance.

Leave Carry Forward

Unused leave can be carried forward according to company policy.
The maximum carry-forward limit is decided by HR.
"""

splitter = RecursiveCharacterTextSplitter(chunk_size=200,chunk_overlap=30)

chunks = splitter.split_text(text)

for index,chunk in enumerate(chunks):
    print(f"\nChunk {index+1}")
    print(chunk)
    print("Character count:", len(chunk))

# Parameter	Meaning
# chunk_size=200	Maximum target size of each chunk, measured in characters by default
# chunk_overlap=30	Target overlap of 30 characters between chunks
# split_text()	Takes text and returns a list of chunks


documents = [
    Document(
        page_content="""
        Annual Leave Policy

        Employees are entitled to 20 days of annual leave every year.
        Employees must submit leave requests through the HR portal.
        """,
        metadata={
            "source": "employee_policy.pdf",
            "page": 1,
            "section": "Annual Leave"
        }
    ),
    Document(
        page_content="""
        Approval Process

        Managers are responsible for approving leave requests.
        Employees should submit their requests at least one week in advance.
        """,
        metadata={
            "source": "employee_policy.pdf",
            "page": 2,
            "section": "Approval Process"
        }
    )
]

##############Now split these documents:##################
spiltter = RecursiveCharacterTextSplitter(chunk_size = 150,chunk_overlap=20,add_start_index=True)
split_documents = splitter.split_documents(documents)
for index, chunk in enumerate(split_documents):
    print(f"\nChunk {index + 1}")
    print("Content:", chunk.page_content)
    print("Metadata:", chunk.metadata)

# Understand what's happening
# - Each Document contains text and metadata.
# - split_documents() splits the document content.
# - The original metadata is carried over to the resulting chunks.
# - add_start_index=True adds the character position where each chunk begins in its original document.

# o/p
# Chunk 1
# Content: Annual Leave Policy
# Metadata: {'source': 'employee_policy.pdf', 'page': 1, 'section': 'Annual Leave'}

# Chunk 2
# Content: Employees are entitled to 20 days of annual leave every year.
# Metadata: {'source': 'employee_policy.pdf', 'page': 1, 'section': 'Annual Leave'}

# Chunk 3
# Content: Employees must submit leave requests through the HR portal.
# Metadata: {'source': 'employee_policy.pdf', 'page': 1, 'section': 'Annual Leave'}

# Chunk 4
# Content: Approval Process
# Metadata: {'source': 'employee_policy.pdf', 'page': 2, 'section': 'Approval Process'}

# Chunk 5
# Content: Managers are responsible for approving leave requests.
# Metadata: {'source': 'employee_policy.pdf', 'page': 2, 'section': 'Approval Process'}

# Chunk 6
# Content: Employees should submit their requests at least one week in advance.
# Metadata: {'source': 'employee_policy.pdf', 'page': 2, 'section': 'Approval Process'}


# Practical exercise — Retrieve chunks with their source
# Now let's simulate something useful for your RAG application.
# Suppose your retrieval system finds a relevant chunk. You want to display the text along with its original page number.
for chunk in split_documents:
    if chunk.metadata["page"]==1:
        print("Source:", chunk.metadata["source"])
        print("Page:", chunk.metadata["page"])
        print("Section:", chunk.metadata["section"])
        print("Content:", chunk.page_content)


################Connect it to embeddings##############
from sentence_transformers import SentenceTransformer
model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
chunk_texts = [chunk.page_content for chunk in split_documents]
chunk_embeddings = model.encode(chunk_texts)
print("Chunks:", len(split_documents)) #Chunks: 6

print("Embedding shape:", chunk_embeddings.shape) #Embedding shape: (6, 384)
