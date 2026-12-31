# ChromaDB Semantic Search

A grocery search engine that finds items by meaning, built with ChromaDB and
Sentence Transformers. ChromaDB handles embedding, storage, and retrieval.

## How it works
1. Creates an in-memory ChromaDB collection that uses cosine distance
2. Adds 14 grocery items with IDs and metadata
3. ChromaDB embeds each item automatically using `all-MiniLM-L6-v2`
4. Embeds the user's query and returns the 3 closest items

Multiple queries can be searched at once by separating them with commas.

## Setup (Windows)
```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

Type `exit` to stop the program.

## Example
```
Search: red banana

Top 3 results for 'red banana':
1. red fruit | ID: food_14 | Distance: 0.2062
2. organic bananas | ID: food_2 | Distance: 0.3518
3. fresh red apples | ID: food_1 | Distance: 0.4252
```

A lower distance means a closer match. "red fruit" ranks above "organic
bananas", which shows that results depend on the meaning of the whole phrase,
not on one matching word.

## What I learned
- ChromaDB generates embeddings for both documents and queries
- Cosine distance is `1 - cosine similarity`, so lower is better
- Search always returns the nearest items, even if none are truly relevant
- `chromadb.Client()` stores data in memory, so it is lost when the program ends

## Next steps
- Save data to disk with `chromadb.PersistentClient`
- Filter results using metadata