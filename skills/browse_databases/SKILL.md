---
name: browse-databases
description: List all PostgreSQL databases, tables, columns, and indexes. Optionally trigger domain summary for a selected table.
---

# Skill: Browse Databases

## What it does
- Lists all non-template databases in the connected PostgreSQL instance
- For a selected database, lists all public tables
- For a selected table, shows:
  - All columns with data types and nullability
  - All indexes (name, uniqueness, primary key flag, indexed columns)
- Optionally calls the `domain-summary` skill for a 5-line AI description

## Key files
- `src/browser.py` — `list_databases()`, `list_tables()`, `list_columns()`, `list_indexes()`
- `src/db.py` — connection factory

## How to invoke
From `main.py` menu: option `1`

## Notes
- Schema is always `public`
- pgvector columns (type `vector`) are highlighted for use with `semantic-search` skill
