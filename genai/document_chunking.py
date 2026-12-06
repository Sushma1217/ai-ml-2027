def split_into_chunks(text, chunk_size,overlap):
 words = text.split()
 if chunk_size<=0:
  raise ValueError("chunk_size must be greater than zero")
 if overlap <0 or overlap>= chunk_size:
   raise ValueError("overlap must be smaller than chunk_size")

 chunks=[]
 start = 0
 while start <len(words):
  end = start+ chunk_size
  chunk_words = words[start:end]
  chunk = " ".join(chunk_words)
  chunks.append(chunk)
  start+= chunk_size - overlap
 return chunks 


# for ex
# chunk_size = 10
# overlap = 3
# First chunk takes words 0–9.
# Second chunk starts at word 7.
# So words 7, 8 and 9 are repeated.
# The next chunk starts 7 words after the previous starting position.
# start += chunk_size - overlap-  This controls how far we move forward before creating the next chunk.


document = """
Employees are entitled to annual leave according to company policy.
Employees must submit leave requests through the HR portal.
Managers are responsible for approving leave requests.
Unused leave can be carried forward according to company policy.
Employees must inform their managers before taking extended leave.
"""

chunks = split_into_chunks(document,chunk_size=15, overlap=4)

for index, chunk in enumerate(chunks):
    print(f"\nChunk {index + 1}:")
    print(chunk)
    print("Word count:", len(chunk.split()))

# Expected behaviour:
# - You'll get multiple chunks.
# - Each chunk will contain at most 15 words.
# - Consecutive chunks will share 4 words, except where the final chunk is shorter.


# 4. Experiment with chunk size and overlap
small_chunks = split_into_chunks(
    document,
    chunk_size=10,
    overlap=2
)

large_chunks = split_into_chunks(
    document,
    chunk_size=25,
    overlap=5
)

print("Small chunks:", len(small_chunks))
print("Large chunks:", len(large_chunks))

# Observe:
# - Smaller chunks produce more pieces.
# - Larger chunks produce fewer pieces.
# - Larger chunks preserve more surrounding context.
# - Smaller chunks can make retrieval more focused.

###############5. Connect chunking with embeddings#################
from sentence_transformers import SentenceTransformer

model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

chunk_embeddings = model.encode(chunks)

print("Number of chunks:", len(chunks))
print("Embedding shape:", chunk_embeddings.shape)
#(number_of_chunks, 384)
# Number of chunks: 5
# Embedding shape: (5, 384)