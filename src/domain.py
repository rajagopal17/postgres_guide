import os
from openai import OpenAI
from src.browser import list_columns

_client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def get_domain_summary(dbname: str, table: str) -> str:
    """Return a 5-line business domain summary for the given table."""
    cols = list_columns(dbname, table)
    col_desc = ", ".join(f"{c['name']} ({c['type']})" for c in cols)

    prompt = (
        f"You are a data analyst. Given the PostgreSQL table '{table}' in database '{dbname}' "
        f"with columns: {col_desc}\n\n"
        "Write exactly 5 concise lines summarizing:\n"
        "1. What this table stores\n"
        "2. The business domain it belongs to\n"
        "3. The primary entity or concept\n"
        "4. Key relationships or notable columns\n"
        "5. Likely use cases or queries run against it\n\n"
        "Reply with exactly 5 lines, no bullet points, no numbering."
    )

    response = _client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=200,
        temperature=0.3,
    )
    return response.choices[0].message.content.strip()
