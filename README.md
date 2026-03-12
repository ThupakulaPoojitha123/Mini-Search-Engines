# Mini Search Engine

## Description
TF-IDF based search engine with inverted index for document retrieval.

## Features
- Inverted index for fast lookup
- TF-IDF scoring algorithm
- Ranked search results
- Text tokenization

## Usage
```python
engine = SearchEngine()
engine.add_document(doc_id, content)
results = engine.search("query", top_k=5)
```

## Run
```bash
python search_engine.py
```
