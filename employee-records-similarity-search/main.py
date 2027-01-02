# PROJECT: Employee Records Similarity Search Engine
# Purpose: Perform semantic search, metadata filtering,
# full-text filtering and combined search on employee records.

# Import ChromaDB for vector database operations
import chromadb

# Import supported embedding functions
from chromadb.utils import embedding_functions

# Import employee dataset from employees.py
from employees import employees


# Main function containing database operations
def main():


 # Initialize the SentenceTransformer embedding function
    ef = embedding_functions.SentenceTransformerEmbeddingFunction(
        model_name="all-MiniLM-L6-v2"
    )

    # Create an in-memory ChromaDB client
    client = chromadb.Client()

    # Define the collection name
    collection_name = "employee_collection"

    # Create a collection using cosine distance
    collection = client.create_collection(
        name=collection_name,
        embedding_function=ef,
        metadata={
            "description": "A collection for storing employee data"
        },
        configuration={
            "hnsw": {"space": "cosine"}
        }
    )

    # Confirm collection creation
    print(f"Collection created: {collection.name}")

        # Create an empty list to store employee documents
    employee_documents = []

    # Iterate through every employee dictionary
    for employee in employees:

        # Combine role, experience and department
        document = (
            f"{employee['role']} with "
            f"{employee['experience']} years of experience "
            f"in {employee['department']}. "
        )

        # Append skills and location
        document += (
            f"Skills: {employee['skills']}. "
            f"Located in {employee['location']}. "
        )

        # Append employment type
        document += (
            f"Employment type: {employee['employment_type']}."
        )

        # Store the completed document in the list
        employee_documents.append(document)



    # Extract unique employee IDs
    employee_ids = [
        employee["id"] for employee in employees
    ]

    # Extract structured attributes for metadata filtering
    employee_metadata = [
        {
            "name": employee["name"],
            "department": employee["department"],
            "role": employee["role"],
            "experience": employee["experience"],
            "location": employee["location"],
            "employment_type": employee["employment_type"]
        }
        for employee in employees
    ]

    # Store IDs, documents and metadata in ChromaDB
    # ChromaDB automatically generates document embeddings
    collection.add(
        ids=employee_ids,
        documents=employee_documents,
        metadatas=employee_metadata
    )

    # Retrieve all records from the collection
    all_items = collection.get()

    # Display collection information
    print("\nCollection contents:")

    # Display the number of stored documents
    print(f"Number of documents: {len(all_items['documents'])}")
        # Execute all employee search demonstrations
    perform_advanced_search(collection)




# Display results returned by semantic similarity search
def display_similarity_results(results, query_text):

    # Display the original query
    print(f"Query: '{query_text}'")

    # Check whether any matching records exist
    if not results or not results["ids"] or not results["ids"][0]:

        print("No matching employees found.")
        return

    # Display the number of retrieved employees
    print(f"Found {len(results['ids'][0])} matching employees:")

    # Combine corresponding IDs, documents and distances
    for i, (doc_id, document, distance) in enumerate(
        zip(
            results["ids"][0],
            results["documents"][0],
            results["distances"][0]
        )
    ):

        # Retrieve metadata for the current employee
        metadata = results["metadatas"][0][i]

        # Display employee name, ID and distance
        print(
            f"\n{i + 1}. {metadata['name']} "
            f"({doc_id}) - Distance: {distance:.4f}"
        )

        # Display role and department
        print(
            f"   Role: {metadata['role']}, "
            f"Department: {metadata['department']}"
        )

        # Display experience and location
        print(
            f"   Experience: {metadata['experience']} years, "
            f"Location: {metadata['location']}"
        )

        # Handle missing document text
        if not document:
            print("   Document: Text not available")

        else:
            # Display the first 100 characters
            print(f"   Document: {document[:100]}...")

# Display results retrieved through metadata filtering
def display_metadata_results(results):

    # Check whether matching records exist
    if not results["ids"]:
        print("No matching employees found.")
        return

    # Display the number of matching records
    print(f"Found {len(results['ids'])} employees:")

    # Iterate through the retrieved metadata dictionaries
    for metadata in results["metadatas"]:

        # Display employee information
        print(
            f"  - {metadata['name']}: "
            f"{metadata['role']} | "
            f"{metadata['experience']} years | "
            f"{metadata['location']}"
        )


# Demonstrate different employee search operations
def perform_advanced_search(collection):

    print("\n=== Similarity Search Examples ===")

    # Search 1: Find employees related to Python development
    print("\n1. Searching for Python developers:")

    # Define the natural language query
    query_text = "Python developer with web development experience"

    # Generate query embedding and retrieve top 3 matches
    results = collection.query(
        query_texts=[query_text],
        n_results=3
    )

    # Display search results
    display_similarity_results(results, query_text)

    # Search 2: Find employees related to leadership
    print("\n2. Searching for leadership and management roles:")

    # Define the second natural language query
    query_text = "team leader manager with experience"

    # Retrieve top 3 semantically similar records
    results = collection.query(
        query_texts=[query_text],
        n_results=3
    )

    # Display search results
    display_similarity_results(results, query_text)

    print("\n=== Metadata Filtering Examples ===")

    # Search 3: Find Engineering employees
    print("\n3. Finding all Engineering employees:")

    # Apply an exact department filter
    results = collection.get(
        where={"department": "Engineering"}
    )

    # Display matching records
    display_metadata_results(results)

    # Search 4: Find employees with at least 10 years experience
    print("\n4. Finding employees with 10+ years experience:")

    # Apply a numerical metadata filter
    results = collection.get(
        where={"experience": {"$gte": 10}}
    )

    # Display matching records
    display_metadata_results(results)

    # Search 5: Find employees in California cities
    print("\n5. Finding employees in California:")

    # Match either San Francisco or Los Angeles
    results = collection.get(
        where={
            "location": {
                "$in": ["San Francisco", "Los Angeles"]
            }
        }
    )

    # Display matching records
    display_metadata_results(results)

    print("\n=== Combined Search ===")

    # Search 6: Find experienced developers in selected cities
    print("\n6. Finding senior developers in major tech cities:")

    # Define the natural language query
    query_text = "senior Python developer full-stack"

    # Combine semantic search with exact metadata conditions
    results = collection.query(
        query_texts=[query_text],
        n_results=5,
        where={
            "$and": [
                {"experience": {"$gte": 8}},
                {
                    "location": {
                        "$in": [
                            "San Francisco",
                            "New York",
                            "Seattle"
                        ]
                    }
                }
            ]
        }
    )

    # Display ranked results satisfying metadata conditions
    display_similarity_results(results, query_text)


    print("\n=== Full-Text Filtering ===")

    # Search 7: Find documents explicitly mentioning Python
    print("\n7. Finding employees with Python in their documents:")

    # Filter documents containing the exact substring Python
    results = collection.get(
        where_document={"$contains": "Python"}
    )

    # Display matching employees
    display_metadata_results(results)

    print("\n=== Semantic + Metadata + Full-Text Search ===")

    # Search 8: Find experienced employees mentioning Python
    print("\n8. Finding experienced Python developers:")

    # Define the semantic search query
    query_text = "Python developer with full-stack experience"

    # Combine semantic ranking with two exact filters
    results = collection.query(
        query_texts=[query_text],
        n_results=3,

        # Require at least 8 years of experience
        where={"experience": {"$gte": 8}},

        # Require Python to appear in the document
        where_document={"$contains": "Python"}
    )

    # Display matching employees
    display_similarity_results(results, query_text)







# Run main() only when this file is executed directly
if __name__ == "__main__":

    # Attempt to execute the application
    try:
        main()

    # Catch and display execution errors
    except Exception as error:
        print(f"Error: {error}")

