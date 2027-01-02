# PRACTICE PROJECT: Book Recommendation System
# Purpose: Apply semantic search, metadata filtering
# and combined search to structured book records.

# Import vector database library
import chromadb

# Import supported embedding functions
from chromadb.utils import embedding_functions

# Import book dataset
from books import books


# Main database operations
def main():

    # Initialize the embedding function
    ef = embedding_functions.SentenceTransformerEmbeddingFunction(
        model_name="all-MiniLM-L6-v2"
    )

    # Create an in-memory ChromaDB client
    client = chromadb.Client()

    # Create a collection for book records
    collection = client.create_collection(
        name="book_collection",
        embedding_function=ef,
        configuration={
            "hnsw": {"space": "cosine"}
        }
    )

    # Confirm successful collection creation
    print(f"Collection created: {collection.name}")

    # Create an empty list for descriptive book documents
    book_documents = []

    # Iterate through each book dictionary
    for book in books:

        # Combine meaningful book attributes into text
        document = (
            f"{book['title']} by {book['author']}. "
            f"{book['description']} "
            f"Themes: {book['themes']}. "
            f"Setting: {book['setting']}. "
            f"Genre: {book['genre']}. "
            f"Published in {book['year']}."
        )

        # Store the completed document
        book_documents.append(document)




    # Extract unique book IDs
    book_ids = [
        book["id"] for book in books
    ]

    # Extract all book attributes except the ID
    book_metadata = [
        {
            key: value
            for key, value in book.items()
            if key != "id"
        }
        for book in books
    ]



# Equivalent traditional Python code to upper list comprehension for book_metadata:

# book_metadata = []

# for book in books:

#     metadata = {}

#     for key, value in book.items():

#         if key != "id":
#             metadata[key] = value

#     book_metadata.append(metadata)


    # Store book records and generate embeddings automatically
    collection.add(
        ids=book_ids,
        documents=book_documents,
        metadatas=book_metadata
    )

    # Display the total number of stored books
    print(f"Number of books: {collection.count()}")    # Execute all book search operations
    perform_book_search(collection)





# Display results from semantic book searches
def display_book_similarity(results):

    # Check whether any matching books exist
    if not results["ids"] or not results["ids"][0]:
        print("No matching books found.")
        return

    # Combine corresponding metadata and distance values
    for i, (metadata, distance) in enumerate(
        zip(
            results["metadatas"][0],
            results["distances"][0]
        )
    ):

        # Display book information and cosine distance
        print(
            f"{i + 1}. {metadata['title']} "
            f"by {metadata['author']} | "
            f"Rating: {metadata['rating']} | "
            f"Distance: {distance:.4f}"
        )


# Display books retrieved through exact filtering
def display_book_metadata(results):

    # Check whether matching records exist
    if not results["ids"]:
        print("No matching books found.")
        return

    # Display the number of matching books
    print(f"Found {len(results['ids'])} books:")

    # Iterate through matching book metadata
    for metadata in results["metadatas"]:

        # Display book information
        print(
            f"{metadata['title']} | "
            f"{metadata['genre']} | "
            f"Rating: {metadata['rating']}"
        )

# Demonstrate different book search operations
def perform_book_search(collection):

    # SEARCH 1: Semantic similarity search
    print("\n1. Magical fantasy adventures:")

    # Retrieve books semantically related to the query
    results = collection.query(
        query_texts=[
            "magical fantasy adventure with friendship and courage"
        ],
        n_results=3
    )

    # Display ranked book recommendations
    display_book_similarity(results)


    # SEARCH 2: Filter books by genre
    print("\n2. Fantasy and Science Fiction books:")

    # Match either Fantasy or Science Fiction
    results = collection.get(
        where={
            "genre": {
                "$in": ["Fantasy", "Science Fiction"]
            }
        }
    )

    # Display matching books
    display_book_metadata(results)


    # SEARCH 3: Filter books by rating
    print("\n3. Books rated 4.0 or higher:")

    # Retrieve books with a minimum rating of 4.0
    results = collection.get(
        where={"rating": {"$gte": 4.0}}
    )

    # Display matching books
    display_book_metadata(results)


    # SEARCH 4: Apply a higher rating requirement
    print("\n4. Books rated 4.3 or higher:")

    # Retrieve books with a minimum rating of 4.3
    results = collection.get(
        where={"rating": {"$gte": 4.3}}
    )

    # Display matching books
    display_book_metadata(results)


    # SEARCH 5: Combine semantic search and metadata filters
    print("\n5. Highly-rated dystopian books:")

    # Retrieve semantically relevant dystopian books
    results = collection.query(
        query_texts=[
            "dystopian society control oppression future"
        ],
        n_results=3,
        where={
            "$and": [
                {"rating": {"$gte": 4.0}},
                {"genre": "Dystopian"}
            ]
        }
    )

    # Display ranked recommendations
    display_book_similarity(results)
    

    








# Execute the application directly
if __name__ == "__main__":

    # Attempt to run the application
    try:
        main()

    # Catch and display execution errors
    except Exception as error:
        print(f"Error: {error}")



   

