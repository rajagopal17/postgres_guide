import os
from openai import OpenAI
from src.db import get_connection

_client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def embed_query(text: str) -> list[float]:
    response = _client.embeddings.create(
        model="text-embedding-3-small",
        input=text,
    )
    return response.data[0].embedding


def semantic_search(
    dbname: str,
    table: str,
    vector_col: str,
    query_text: str,
    top_k: int = 7,
    text_col: str | None = None,
) -> tuple[list[str], list[tuple]]:
    """Embed query_text and return top_k most similar rows via cosine similarity."""
    embedding = embed_query(query_text)
    vector_literal = "[" + ",".join(str(v) for v in embedding) + "]"

    select = f"{text_col}," if text_col else "*,"

    conn = get_connection(dbname)
    try:
        with conn.cursor() as cur:
            sql = f"""
                SELECT {select} 1 - ({vector_col} <=> '{vector_literal}'::vector) AS similarity
                FROM {table}
                ORDER BY {vector_col} <=> '{vector_literal}'::vector
                LIMIT {top_k};
            """
            cur.execute(sql)
            columns = [desc[0] for desc in cur.description]
            rows = cur.fetchall()
    finally:
        conn.close()

    return columns, rows
