# Vector Database Labs: From Embeddings to RAG

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![ChromaDB](https://img.shields.io/badge/ChromaDB-Vector_Database-orange?style=flat-square)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white)
![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?style=flat-square&logo=pytorch&logoColor=white)
![RAG](https://img.shields.io/badge/RAG-Generative_AI-purple?style=flat-square)
![IBM Granite](https://img.shields.io/badge/IBM-Granite-052FAD?style=flat-square)

## Overview

A collection of four hands-on projects exploring vector databases,
text embeddings, semantic search, similarity calculations,
recommendation systems, and Retrieval-Augmented Generation (RAG).

These projects were developed while completing the IBM course
**Vector Databases for RAG**.

The repository demonstrates a progressive learning journey, starting
with the mathematical foundations of vector similarity and advancing
toward conversational RAG applications powered by vector databases
and large language models.

## Learning Objectives

- Understand vector embeddings and high-dimensional representations.
- Implement similarity search from scratch using NumPy.
- Work with cosine similarity, Euclidean distance, and dot products.
- Store, index, and retrieve embeddings using ChromaDB.
- Understand HNSW-based vector indexing.
- Implement semantic search and metadata filtering.
- Build recommendation systems using structured datasets.
- Perform CRUD operations on vector databases.
- Integrate vector retrieval with large language models.
- Build interactive Retrieval-Augmented Generation applications.

## Projects

| # | Project | Key Concepts | Status |
|---|---------|-------------|--------|
| 01 | [Manual Similarity Search](./similarity-search-by-hand/) | Vector mathematics, embeddings, cosine similarity | Completed |
| 02 | [ChromaDB Semantic Search](./chromadb-semantic-search/) | Vector storage, indexing, semantic retrieval | Completed |
| 03 | [Employee Records Similarity Search](./employee-records-similarity-search/) | Metadata filtering, structured data, recommendations | Completed |
| 04 | [Food Recommendation and RAG System](./food-recommendation-system/) | Advanced retrieval, LLM integration, RAG | Completed |

## Project 01: Manual Similarity Search Engine

An implementation of semantic similarity search without relying
on a vector database.

### Key Features

- Text embedding generation using SentenceTransformers.
- Manual Euclidean distance calculations.
- Dot product and vector normalization.
- Cosine similarity and cosine distance.
- Matrix-based vector comparisons.
- Ranking documents according to semantic relevance.

### Technologies

Python, NumPy, SentenceTransformers.

[Explore Project](./similarity-search-by-hand/)

## Project 02: ChromaDB Semantic Search Engine

A semantic search engine that automates embedding generation,
vector storage, indexing, and retrieval using ChromaDB.

### Key Features

- ChromaDB client and collection management.
- Automatic embedding generation.
- HNSW-based vector indexing.
- Document storage with unique IDs and metadata.
- Single-query and multiple-query semantic search.
- Ranked retrieval based on cosine distance.

### Technologies

Python, ChromaDB, SentenceTransformers, PyTorch.

[Explore Project](./chromadb-semantic-search/)

## Project 03: Employee Records Similarity Search

An advanced semantic search application for retrieving structured
employee records using vector similarity and filtering conditions.

### Key Features

- Structured data processing.
- Conversion of employee records into searchable documents.
- Semantic similarity search.
- Metadata and numerical filtering.
- Full-text document filtering.
- Combined semantic and filtered retrieval.
- Reusable search functions and error handling.

### Additional Implementation

A book recommendation system supporting:

- Genre-based filtering.
- Rating thresholds.
- Publication year filtering.
- Page-count ranges.
- Theme-based recommendations.

### Technologies

Python, ChromaDB, SentenceTransformers, PyTorch.

[Explore Project](./employee-records-similarity-search/)

## Project 04: Food Recommendation and RAG System

A modular food recommendation system combining semantic search,
structured filtering, and conversational AI.

### Applications

#### 1. Interactive Food Search

- Natural-language food searches.
- Ranked food recommendations.
- Cuisine and nutritional information.
- Interactive command-line interface.
- Search history and related suggestions.

#### 2. Advanced Food Search

- Cuisine-based filtering.
- Calorie-budget filtering.
- Ingredient-based matching.
- Combined search conditions.
- Top-K result retrieval.

#### 3. Conversational RAG Chatbot

- Semantic context retrieval using ChromaDB.
- Prompt augmentation with retrieved food records.
- IBM Granite LLM integration through Watsonx.ai.
- Conversation history.
- Contextual food recommendations.
- Local retrieval fallback without an LLM.

### Additional Features

- CRUD operations.
- Calorie checker.
- Configurable Top-K retrieval.
- Search performance comparison.
- Embedding inspection and metadata validation.

### Technologies

Python, ChromaDB, SentenceTransformers, NumPy, PyTorch,
IBM Watsonx.ai, IBM Granite, python-dotenv.

[Explore Project](./food-recommendation-system/)

## Learning Progression

```mermaid
flowchart TD
    A["Vector Mathematics and Embeddings"]
    B["Manual Similarity Search"]
    C["ChromaDB Vector Database"]
    D["Semantic Search and Indexing"]
    E["Metadata and Advanced Filtering"]
    F["Recommendation Systems"]
    G["Retrieval-Augmented Generation"]

    A --> B --> C --> D --> E --> F --> G
```

## RAG Architecture

```mermaid
flowchart TD
    A["Food Dataset"] --> B["Document Processing"]
    B --> C["SentenceTransformer Embeddings"]
    C --> D["ChromaDB Vector Store"]
    E["User Query"] --> F["Query Embedding"]
    F --> D
    D --> G["Relevant Food Records"]
    G --> H["Context Preparation"]
    H --> I["Augmented Prompt"]
    I --> J["IBM Granite LLM"]
    J --> K["Contextual Response"]
```

## Technology Stack

| Technology | Purpose |
|------------|---------|
| Python | Core programming language |
| NumPy | Vector mathematics and numerical operations |
| ChromaDB | Vector storage, indexing, and retrieval |
| SentenceTransformers | Text embedding generation |
| PyTorch | Machine learning backend |
| IBM Watsonx.ai | LLM integration |
| IBM Granite | Contextual response generation |
| python-dotenv | Environment variable management |

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/Fariz-Wani/vector-database-labs.git
cd vector-database-labs
```

### 2. Navigate to a project

```bash
cd chromadb-semantic-search
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Linux or macOS:

```bash
source venv/bin/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python main.py
```

Refer to each project's README for its specific setup instructions
and application entry points.

## API Requirements

Projects 01, 02, and 03 do not require paid APIs or API keys.

The interactive and advanced food search applications in Project 04
can also run locally without LLM credentials.

The Granite-powered RAG chatbot requires valid IBM Watsonx.ai
credentials. A local retrieval fallback is available for testing
without an LLM.

Never commit API keys or environment credentials to GitHub.

## Project Status

- [x] Project 01: Manual Similarity Search Engine
- [x] Project 02: ChromaDB Semantic Search Engine
- [x] Project 03: Employee Records Similarity Search
- [x] Project 04: Food Recommendation and RAG System

## Key Takeaways

Through these projects, I developed practical experience in:

- Vector representations and similarity mathematics.
- Vector database architecture and operations.
- Semantic information retrieval.
- Structured and unstructured data processing.
- Recommendation system development.
- Retrieval-Augmented Generation.
- Integrating vector databases with generative AI applications.

## Acknowledgements

These projects are based on the practical labs and learning
exercises from IBM's **Vector Databases for RAG** course.

This repository documents my hands-on learning and implementation
of the concepts covered throughout the course.

## Author

**Fariz Wani**

[GitHub Profile](https://github.com/Fariz-Wani)
