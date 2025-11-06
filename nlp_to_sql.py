from openai import OpenAI
import re

client = OpenAI()

SCHEMA = """
Table: users
Columns:
- id: integer, primary key, autoincrement
- name: text
- age: integer
- profession: text  
"""

# Basic sql safety check
ALLOWED_WORDS = ("SELECT", "INSERT")
DANGEROUS_WORDS = ("DELETE", "UPDATE", "DROP", "ALTER", "TRUNCATE")

# Function to check for database safety 
def is_query_safe(query: str) -> bool:
    """Check if the SQL query is safe to execute."""
    query_upper = query.strip().upper()
    # if any(dangerous_word in query_upper for dangerous_word in DANGEROUS_WORDS):
    if not any(word.startswith(query_upper) for word in ALLOWED_WORDS):
        return False
    for tok in DANGEROUS_WORDS:
        if tok in query_upper:
         return False
    return True


# Function to convert natural language to SQL
def convert_nl_to_sql(prompt: str) -> str:
    system_msg = (
        "You are an expert SQL generator. Given an input question by the user, generate a syntactically correct SQL query for sqlite3 database."
        "Use the schema below, only return the SQL query"
        "Use single quote for string literals, if the input is ambiguous, ask for clarification."
        "by returning `--CLARIFY: <question>` (the client will detect this). "
        "Never generate destructive SQL (DROP, ALTER, DELETE, TRUNCATE, PRAGMA, etc.)."
    )
    user_msg = f"Schema:\n{SCHEMA}\n\nUser Request: {prompt}\nReturn only SQL query or `--CLARIFY: <question>`"

    response = client.chat.completions.create(
       model="gpt-4o-mini",
       messages=[
          {"role":"system","content":system_msg},
          {"role":"user","content":user_msg}
       ],
       temperature=0,
       max_tokens=500,
    )

    sql_text = response.choices[0].message.content.strip()
    return sql_text