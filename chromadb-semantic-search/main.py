# PROJECT: ChromaDB Semantic Search Engine
# Purpose: Understand automatic embedding generation,
# vector storage and semantic retrieval using ChromaDB.

# Import ChromaDB for vector database operations
import chromadb

# Import embedding functions supported by ChromaDB
from chromadb.utils import embedding_functions

# Create the embedding function for documents and queries
ef = embedding_functions.SentenceTransformerEmbeddingFunction(
    model_name="all-MiniLM-L6-v2"
)

# Create an in-memory ChromaDB client
client = chromadb.Client()

# Create a collection with cosine distance
collection = client.create_collection(
    name="my_grocery_collection",
    embedding_function=ef,
    metadata={
        "description": "A collection for storing grocery data"
    },
    configuration={
        "hnsw": {
            "space": "cosine"
        }
    }
)

print("Collection created successfully")


texts = [
    "fresh red apples",
    "organic bananas",
    "ripe mangoes",
    "whole wheat bread",
    "farm-fresh eggs",
    "natural yogurt",
    "frozen vegetables",
    "grass-fed beef",
    "free-range chicken",
    "fresh salmon fillet",
    "aromatic coffee beans",
    "pure honey",
    "golden apple",
    "red fruit"
]

# Generate a unique ID for every document
ids = [
    f"food_{index + 1}"
    for index, _ in enumerate(texts)
]

# Create one metadata dictionary for every document
metadatas = [
    {
        "source": "grocery_store",
        "category": "food"
    }
    for _ in texts
]


# Store documents, IDs and metadata in ChromaDB
# ChromaDB automatically generates the embeddings
collection.add(
    documents=texts,
    ids=ids,
    metadatas=metadatas
)

# Retrieve all stored documents
all_items = collection.get()

# Display the total number of stored documents
print("Number of documents:", len(all_items["documents"]))


# Define a reusable search function
def perform_similarity_search(collection, query_term):

    # Convert a single string into a list
    if isinstance(query_term, str):
        query_term = [query_term]

    # Search for all provided queries
    results = collection.query(
        query_texts=query_term,
        n_results=3
    )

    # Loop through each query
    for q in range(len(query_term)):

        # Display the current query
        print(f"\nTop 3 results for '{query_term[q]}':")

        # Check whether the current query has results
        if not results["ids"][q]:
            print("No documents found")
            continue

        # Loop through the results of the current query
        for i in range(len(results["ids"][q])):

            # Extract the document ID
            doc_id = results["ids"][q][i]

            # Extract the document text
            text = results["documents"][q][i]

            # Extract the cosine distance
            distance = results["distances"][q][i]

            # Handle missing document text
            if not text:
                text = "Text not available"

            # Display the ranked result
            print(f"{i + 1}. {text} | ID: {doc_id} | Distance: {distance:.4f}")


# Display instructions for the user
print("\nGrocery Semantic Search Engine")
print("Enter one or multiple queries separated by commas.")
print("Type exit to stop the program.")

# Keep accepting queries until the user exits
while True:

    # Accept and clean user input
    user_input = input("\nSearch: ").strip()

    # Stop the program when the user enters exit
    if user_input.lower() == "exit":
        print("Search engine closed.")
        break

    # Ignore empty input
    if not user_input:
        continue

    # Convert comma-separated input into a list of queries
    queries = [
        query.strip()
        for query in user_input.split(",")
        if query.strip()
    ]

    # Ignore input containing only commas or spaces
    if not queries:
        continue

    # Perform semantic search
    perform_similarity_search(collection, queries)



