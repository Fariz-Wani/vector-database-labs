# Employee Records Similarity Search Engine

A search application built with ChromaDB and SentenceTransformers. It finds employee records using natural language queries, exact metadata conditions and document text.

The project also includes a **Book Recommendation System**, a practice exercise that applies the same approach to a different dataset.

Everything runs locally. No LLM, API key or paid credits are required.

## Features

- **Semantic search:** finds records by meaning
- **Metadata filtering:** finds records by exact conditions, such as department, experience or rating
- **Full-text filtering:** finds records whose documents contain specific text
- **Combined search:** ranks by meaning while applying exact filters

## Tech Stack

| Tool | Purpose |
|---|---|
| Python | Application code |
| ChromaDB | Stores and searches embeddings, documents and metadata |
| SentenceTransformers | Converts text into embeddings |
| PyTorch | Runs the embedding model |

- **Embedding model:** `all-MiniLM-L6-v2` (384 dimensions)
- **Distance metric:** cosine distance (lower means more similar)

## How It Works

```text
Python dictionaries
        |
        v
Descriptive text + IDs + metadata
        |
        v
SentenceTransformer embeddings
        |
        v
ChromaDB collection
        |
        v
Semantic / metadata / full-text / combined search
        |
        v
Matching records
```

## Project Structure

```text
employee-records-similarity-search/
|-- main.py                    # Employee search application
|-- employees.py               # 15 employee records
|-- books_advanced_search.py   # Book recommendation application
|-- books.py                   # 8 book records
|-- debug_examples.py          # Python practice examples
|-- requirements.txt
|-- .gitignore
`-- README.md
```

## Setup

These commands are for Windows PowerShell. Run them from the project folder.

**1. Create and activate a virtual environment**

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**2. Install the dependencies**

```powershell
python -m pip install --upgrade pip
python -m pip install torch --index-url https://download.pytorch.org/whl/cpu
python -m pip install -r requirements.txt
```

`requirements.txt` contains:

```text
chromadb==1.0.12
sentence-transformers==4.1.0
posthog<6
```

The first run needs internet access to download the embedding model.

## Usage

```powershell
# Employee search
python main.py

# Book recommendations
python books_advanced_search.py

# Python practice examples
python debug_examples.py
```

## Employee Searches

| # | Search | Type | Expected results |
|---|---|---|---|
| 1 | Python developers | Semantic | 3 |
| 2 | Leadership and management roles | Semantic | 3 |
| 3 | Engineering department | Metadata | 8 |
| 4 | 10+ years of experience | Metadata | 6 |
| 5 | San Francisco or Los Angeles | Metadata | 3 |
| 6 | Senior developers, 8+ years, in selected cities | Semantic + metadata | 4 |
| 7 | Documents containing "Python" | Full-text | 2 |
| 8 | Python in document, 8+ years | All three | 1 |

## Book Searches

| # | Search | Type | Expected results |
|---|---|---|---|
| 1 | Magical fantasy adventures | Semantic | 3 |
| 2 | Fantasy or Science Fiction | Metadata | 4 |
| 3 | Rating 4.0 or higher | Metadata | 8 |
| 4 | Rating 4.3 or higher | Metadata | 5 |
| 5 | Dystopian, rating 4.0 or higher | Semantic + metadata | 2 |
| 6 | Published in the 1960s | Metadata | 2 |
| 7 | 200 to 400 pages | Metadata | 5 |
| 8 | Within 50 pages of 300 | Metadata | 1 |
| 9 | Contains "friendship" and "courage" | Full-text | 1 |

Semantic rankings and distances may vary slightly between library versions.

## Example: Combined Search

```python
results = collection.query(
    query_texts=["Python developer with full-stack experience"],
    n_results=3,
    where={"experience": {"$gte": 8}},
    where_document={"$contains": "Python"}
)
```

This returns Alex Rodriguez. John Doe also lists Python, but has only 5 years of experience.

## `query()` vs `get()`

| `collection.query()` | `collection.get()` |
|---|---|
| Ranks records by similarity | Retrieves records without ranking |
| Returns distances | Does not return distances |
| Returns nested lists | Returns flat lists |
| Supports metadata and document filters | Supports metadata and document filters |

## Limitations

- Data is stored in memory and is lost when the program ends. Use `chromadb.PersistentClient` to keep it.
- Semantic search measures relevance, not eligibility. A result may not have every skill in the query.
- The datasets are small samples made for learning.

## Troubleshooting

| Problem | Solution |
|---|---|
| `Failed to send telemetry event` | Harmless. Run `pip install "posthog<6"` to remove the message |
| `ModuleNotFoundError` | Activate `venv` and install the requirements |
| Output stops after the document count | Check that `main()` calls `perform_advanced_search(collection)` |
| Model download fails | Check your internet connection and run it again |

## What I Learned

- Converting structured records into text for embeddings
- Storing documents, IDs and metadata in ChromaDB
- Filtering with `$gte`, `$in`, `$and` and `$contains`
- Combining semantic ranking with exact filters
- Reusing one search design for different datasets

These techniques are also used in RAG applications, where metadata filters limit which documents are retrieved before they are sent to an LLM.

## Acknowledgement

Based on an IBM lab from the *Vector Databases for RAG* course, with separate dataset files, reusable display functions, full-text filtering and additional search examples.