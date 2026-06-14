# postgres_guide

A rich terminal CLI to explore and query your PostgreSQL database running on Docker.

## Features

- Browse all databases, tables, and indexes
- Run raw SQL queries interactively
- Semantic search using OpenAI embeddings (`text-embedding-3-small`) over pgvector columns
- AI-generated 5-line domain summary per table via OpenAI

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Copy `.env` and fill in your credentials:
   ```bash
   cp .env .env.local
   ```
   The `.env` file is pre-filled for the Docker PostgreSQL setup on port `5434`.

3. Add your OpenAI API key to `.env`:
   ```
   OPENAI_API_KEY=sk-...
   ```

4. Run the app:
   ```bash
   python main.py
   ```

## Project Structure

```
postgres_guide/
├── main.py                  # Entry point — rich terminal menu
├── src/
│   ├── db.py                # DB connection manager
│   ├── browser.py           # List DBs, tables, indexes
│   ├── query.py             # Raw SQL execution
│   ├── semantic.py          # Embedding + pgvector similarity search
│   └── domain.py            # OpenAI domain summary
├── skills/
│   ├── browse_databases/SKILL.md
│   ├── query_sql/SKILL.md
│   ├── semantic_search/SKILL.md
│   └── domain_summary/SKILL.md
├── agents/
│   └── postgres_agent/AGENT.md
├── .env                     # Credentials (gitignored)
├── .gitignore
└── requirements.txt
```

## Usage

| Option | Description |
|--------|-------------|
| Browse | Navigate DBs → tables → indexes |
| Query SQL | Type raw SQL, see results in a table |
| Semantic Search | Enter natural language, get top 7 similar rows |
| Domain Summary | Get a 5-line AI summary of any table's purpose |
