---
name: domain-summary
description: Generate a 5-line AI business domain summary for any PostgreSQL table using OpenAI GPT-4o-mini.
---

# Skill: Domain Summary

## What it does
- Reads the column names and types for the selected table
- Sends them to OpenAI `gpt-4o-mini` with a structured prompt
- Returns exactly 5 lines covering:
  1. What the table stores
  2. The business domain it belongs to
  3. The primary entity or concept
  4. Key relationships or notable columns
  5. Likely use cases or queries

## Key files
- `src/domain.py` — `get_domain_summary(dbname, table)`
- `src/browser.py` — `list_columns()` (used to build the prompt)

## How to invoke
- From within the Browse flow (option `1`): prompted after viewing a table's schema
- Can also be called directly from code: `get_domain_summary(dbname, table)`

## Model used
`gpt-4o-mini` via OpenAI Chat Completions API

## Notes
- Always produces exactly 5 lines — enforced by the prompt
- Temperature is 0.3 for consistent, factual output
