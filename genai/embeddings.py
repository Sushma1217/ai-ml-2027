from sentence_transformers import SentenceTransformer 
from sklearn.metrics.pairwise import cosine_similarity

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"
model = SentenceTransformer(MODEL_NAME)

sentences = [
    "How can I reset my password?",
    "I forgot my login credentials.",
    "The weather is very pleasant today."
]

embeddings = model.encode(sentences)
print(embeddings)
# [[ 0.00092285 -0.06385595 -0.07050787 ...  0.05942924  0.01053851
#   -0.06680041]
#  [-0.00551676 -0.03698803  0.01238084 ...  0.04864854 -0.09961512
#   -0.08388177]
#  [-0.01492748  0.11314107  0.11990369 ...  0.00694811 -0.08844446
#    0.04892784]]
print(embeddings.shape) #(3, 384)

# SentenceTransformer() loads a pretrained embedding model.
# model.encode() converts each sentence into a numerical vector.
# embeddings contains one vector for each sentence.
# embeddings.shape tells you the dimensions of the resulting array.

################## Calculate similarity between sentences###########
similarity_matrix = cosine_similarity(embeddings)
print(similarity_matrix)
#[[ 1.          0.6244978  -0.08476432]
#  [ 0.6244978   1.         -0.03390576]
#  [-0.08476432 -0.03390576  1.0000002 ]]

# Understand:
# - Sentence 1 compared with itself = 1.
# - Sentence 1 and sentence 2 should have relatively high similarity.
# - Sentence 1 and sentence 3 should have relatively low similarity.

# 4. Practical exercise — Search by meaning
documents = [
    "You can reset your password through account settings.",
    "Our office will remain closed on public holidays.",
    "To recover your account, use the forgot password option."
]
# A user asks:
query = "I cannot log into my account. How do I recover it?"

document_embeddings = model.encode(documents,convert_to_numpy=True)
query_embedding = model.encode([query],convert_to_numpy=True)
similarity_scores = cosine_similarity(query_embedding,document_embeddings)[0]
for document, score in zip(documents,similarity_scores):
    print(f"Score: {score:.4f}")
    print(document)
    print()

#     Score: 0.6001
# You can reset your password through account settings.

# Score: -0.0325
# Our office will remain closed on public holidays.

# Score: 0.7585
# To recover your account, use the forgot password option.

# Expected behaviour:
# - The password-reset document should rank highly.
# - The account-recovery document should also rank highly.
# - The office-holiday document should rank lower.

#############Sort by relevance##############
ranked_results = sorted(zip(documents,similarity_scores),key=lambda item:item[1],reverse=True)
for document, score in ranked_results:
    print(f"{score:.4f} - {document}")

# 0.7585 - To recover your account, use the forgot password option.
# 0.6001 - You can reset your password through account settings.
# -0.0325 - Our office will remain closed on public holidays.