# Similarity Search by Hand

A small semantic search engine built with NumPy and Sentence Transformers,
without a vector database or LLM.

## How it works
1. Converts four documents into 384-dimensional embeddings using
   `paraphrase-MiniLM-L6-v2`
2. Compares two documents using Euclidean distance, dot product, and cosine
   similarity
3. Embeds the user's query and scores it against every document
4. Returns the document with the highest cosine similarity

## Setup (Windows)
```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

## Example
```
Enter your search query: Who is responsible for a coding project and fixing others' mistakes?
Document 1: 0.3856
Document 2: 0.2896
Document 3: -0.1003
Document 4: 0.0251

Best matching document:
Bugs introduced by the intern had to be squashed by the lead developer.
```

The query and the matching document share no important keywords. The match
comes from meaning, which a plain keyword search would miss.

## What I learned
- Embeddings represent the meaning of text as vectors
- After normalization, cosine similarity is just a dot product
- The top result is only the best available match, so a low score can mean
  that no document is truly relevant
- Vector databases store embeddings and make this search fast at scale