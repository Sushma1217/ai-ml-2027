# Read the PDF
from pypdf import PdfReader

pdf_path = "data/sample_policy.pdf"
reader = PdfReader(pdf_path)

print("Total pages:", len(reader.pages))

for page_number, page in enumerate(reader.pages, start=1):
 text = page.extract_text()
 print(f"\nPage {page_number}")
 print(text[:500] if text else "No text extracted")

 #What each part does:
# - PdfReader() opens the PDF.
# - reader.pages gives access to individual pages.
# - extract_text() extracts readable text from a page.
# - enumerate(..., start=1) gives human-readable page numbers.

# Important: pypdf extracts text from text-based PDFs. It does not perform OCR on scanned pages that contain only images.


# Session 2 — Convert PDF pages into Documents and chunks
from pathlib import Path
from langchain_core.documents import Document 

pdf_name = Path(pdf_path).name
documents =[]

for page_number, page in enumerate(reader.pages, start=1):
 text = page.extract_text()
 if not text or not text.strip():
  print(f"Skipping page {page_number}: no extractable text")
  continue
 document = Document(page_content =text,metadata={"source":pdf_name,"page":page_number,"total_pages":len(reader.pages)})
 documents.append(document)
 print("\nDocuments created:", len(documents))
for document in documents:
 print("\nMetadata:",document.metadata)
 print("Content preview:", document.page_content[:200])


##########Split the Documents#############
from langchain_text_splitters import RecursiveCharacterTextSplitter

splitter = RecursiveCharacterTextSplitter(chunk_size=500,chunk_overlap=80,add_start_index=True)
chunks = splitter.split_documents(documents)
print("\nTotal chunks:", len(chunks))
for index,chunk in enumerate(chunks):
   print(f"\nChunk {index + 1}")
   print("Content:", chunk.page_content[:200])
   print("Metadata:", chunk.metadata)

# Generate embeddings for PDF chunks############
from sentence_transformers import SentenceTransformer
model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

chunk_texts = [chunk.page_content for chunk in chunks]
chunk_embeddings = model.encode(chunk_texts)
print("\nTotal chunks:", len(chunks))
print("Embedding shape:", chunk_embeddings.shape)

print("\nFirst chunk metadata:")
if chunks:
    print("\nFirst chunk metadata:")
    print(chunks[0].metadata)
else:
    print("No chunks were created.")