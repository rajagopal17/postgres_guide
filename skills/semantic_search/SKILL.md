---
name: semantic-search
description: Embed a natural language query with OpenAI text-embedding-3-small and retrieve top 7 similar rows from a pgvector column.
---

# Skill: Semantic Search

## What it does
- User selects a database and table
- Auto-detects columns of type `vector` (pgvector)
- If multiple vector columns exist, prompts user to pick one
- Embeds the user's query text using `text-embedding-3-small`
- Runs cosine similarity search (`<=>` operator) against the selected vector column
- Returns top 7 most similar rows

## Key files
- `src/semantic.py` — `embed_query()`, `semantic_search()`
- `src/browser.py` — `list_vector_columns()`

## How to invoke
From `main.py` menu: option `3`

## Model used
`text-embedding-3-small` via OpenAI API

## Notes
- Does NOT chunk or upsert data — embeddings must already exist in the table
- Similarity score is included as a `similarity` column in results (0–1, higher = more similar)
- Requires `pgvector` extension enabled in the target database
