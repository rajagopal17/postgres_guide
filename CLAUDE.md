# postgres_guide — Claude Instructions

## Project Purpose
A rich terminal CLI for exploring and querying PostgreSQL (Docker, port 5434).

## Skills Available
- `skills/browse_databases/SKILL.md` — list DBs, tables, indexes
- `skills/query_sql/SKILL.md` — run raw SQL queries
- `skills/semantic_search/SKILL.md` — embed query + pgvector similarity search
- `skills/domain_summary/SKILL.md` — OpenAI 5-line domain summary

## Agent
- `agents/postgres_agent/AGENT.md` — the main orchestrating agent

## Key Files
- `src/db.py` — DB connection (reads from `.env`)
- `src/browser.py` — schema exploration logic
- `src/query.py` — SQL execution
- `src/semantic.py` — embedding + cosine similarity search
- `src/domain.py` — domain summary via OpenAI

## Environment
- PostgreSQL on Docker: `localhost:5434`, user `postgres`
- OpenAI API used for: domain summaries + `text-embedding-3-small` embeddings
- Credentials live in `.env` (gitignored)

## Rules
- Never hardcode credentials — always read from `.env` via `python-dotenv`
- Semantic search: embed query only, do NOT upsert or chunk data
- Domain summary: always exactly 5 lines
- pgvector columns are auto-detected by type `vector`
