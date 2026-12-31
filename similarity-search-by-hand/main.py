# PROJECT: Manual Similarity Search Engine
# Purpose: Understand vector similarity and semantic retrieval
# without using a vector database or LLM.

# Import NumPy for mathematical vector operations
import numpy as np

# Import the model used to generate text embeddings
from sentence_transformers import SentenceTransformer

# Create four documents for semantic search
documents = [
    "Bugs introduced by the intern had to be squashed by the lead developer.",
    "Bugs found by the quality assurance engineer were difficult to debug.",
    "Bugs are common throughout the warm summer months, according to the entomologist.",
    "Bugs, in particular spiders, are extensively studied by arachnologists."
]

# Load the pretrained embedding model
model = SentenceTransformer("paraphrase-MiniLM-L6-v2")


# Convert all four documents into numerical vectors
embeddings = model.encode(documents)

# Display the dimensions of the embedding matrix
print("Embedding shape:", embeddings.shape)

# Display the first five components of the first embedding
print("First embedding:", embeddings[0][:5])


# Select the first document's embedding
A = embeddings[0]

# Select the second document's embedding
B = embeddings[1]

# Calculate Euclidean distance between both vectors
euclidean_distance = np.linalg.norm(A - B)

# Display the distance
print("Euclidean distance:", euclidean_distance)

# Calculate dot product between both document embeddings
dot_product = np.dot(A, B)

# Display the similarity score
print("Dot product:", dot_product)

# Calculate the magnitude of every document embedding
norms = np.linalg.norm(embeddings, axis=1, keepdims=True)

# Divide every embedding by its magnitude
normalized_embeddings = embeddings / norms

# Calculate cosine similarity between Document 1 and Document 2
cosine_similarity = np.dot(
    normalized_embeddings[0],
    normalized_embeddings[1]
)

# Convert cosine similarity into cosine distance
cosine_distance = 1 - cosine_similarity

# Display both scores
print("Cosine similarity:", cosine_similarity)
print("Cosine distance:", cosine_distance)


# Accept a search query from the user
query = input("\nEnter your search query: ")

# Convert the query into an embedding
query_embedding = model.encode(query)

# Normalize the query embedding
normalized_query = query_embedding / np.linalg.norm(query_embedding)

# Compare the query against all document embeddings
similarities = normalized_embeddings @ normalized_query

# Display similarity scores for every document
for i, score in enumerate(similarities):
    print(f"Document {i + 1}: {score:.4f}")

# Find the index of the highest similarity score
best_index = np.argmax(similarities)

# Retrieve the most relevant document
print("\nBest matching document:")
print(documents[best_index])

# Display its similarity score
print("Similarity score:", similarities[best_index])
