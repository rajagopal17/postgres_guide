---
name: query-sql
description: Execute raw SQL against any database and display results in a rich table.
---

# Skill: Query SQL

## What it does
- Lets the user select a database
- Shows available tables as a hint
- Accepts any raw SQL with a pre-filled `SELECT * FROM <table> LIMIT 10` template
- Executes the query and renders results in a rich terminal table
- Shows row count for DML statements (INSERT/UPDATE/DELETE)

## Key files
- `src/query.py` — `run_sql(dbname, sql)`
- `src/db.py` — connection factory

## How to invoke
From `main.py` menu: option `2`

## Notes
- No query sanitization — designed for trusted internal use
- DML requires the table to be writable; DDL is possible but use with care
