import os
import openai
import sqlparse
import re
from dotenv import load_dotenv
from sqlalchemy import schema, text
from sqlalchemy.exc import SQLAlchemyError
from database import engine, get_schema

# Load environment variables
load_dotenv()

# Set OpenAI API key
from openai import OpenAI
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


# -------------------------------
# Clean SQL from LLM response
# -------------------------------
def clean_sql_output(response_text):
    """Removes markdown formatting and extracts the raw SQL query"""

    # Remove Markdown SQL blocks
    clean_query = re.sub(r"```sql\n(.+?)\n```", r"\1", response_text, flags=re.DOTALL)

    # Extract SQL (SELECT / WITH)
    sql_match = re.search(r"(SELECT|WITH).*?;", clean_query, re.DOTALL | re.IGNORECASE)

    return sql_match.group(0) if sql_match else clean_query.strip()


# -------------------------------
# Validate SQL
# -------------------------------
def validate_sql_query(sql_query):
    """Validates the SQL query syntax before execution."""
    try:
        parsed = sqlparse.parse(sql_query)
        if not parsed or len(parsed) == 0:
            return False, "Invalid SQL Syntax."
        return True, None
    except Exception as e:
        return False, str(e)


# -------------------------------
# Generate SQL using LLM
# -------------------------------
import requests

def generate_sql_query(nl_query):
    try:
        schema = get_schema()

        schema_text = "\n".join(
            [f"{table}({', '.join(columns)})" for table, columns in schema.items()]
        )

        prompt = f"""
You are an expert SQL generator.

Database Schema:
{schema_text}

Rules:
- Only return SQL
- No explanation

User Request:
{nl_query}

SQL:
"""

        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "llama3",
                "prompt": prompt,
                "stream": False
            }
        )

        raw_sql = response.json()["response"]

        return clean_sql_output(raw_sql)

    except Exception as e:
        print("OLLAMA ERROR:", e)
        return None

# -------------------------------
# Suggest Index (Query Optimization)
# -------------------------------
def suggest_index(sql_query):
    """Suggests indexes for the executed SQL query."""
    try:
        with engine.connect() as connection:
            explain_query = f"EXPLAIN {sql_query}"
            result = connection.execute(text(explain_query))
            execution_plan = result.fetchall()

        print("\nQuery Execution Plan:")
        for row in execution_plan:
            print(row)

        return "Consider adding indexes on columns used in WHERE, JOIN, and ORDER BY."

    except Exception as e:
        return f"Could not generate execution plan: {e}"


# -------------------------------
# Execute SQL Query
# -------------------------------
def execute_query(sql_query):
    with engine.connect() as connection:
        result = connection.execute(text(sql_query))

        columns = result.keys()
        rows = result.fetchall()

    # ✅ Convert to structured JSON
    results = [
        dict(zip(columns, row))
        for row in rows
    ]

    index_suggestion = suggest_index(sql_query)

    return {
        "results": results,
        "optimization_tips": index_suggestion,
    }


# -------------------------------
# Main Program
# -------------------------------
if __name__ == "__main__":
    nl_query = input("Enter your natural language query: ")

    sql_query = generate_sql_query(nl_query)

    if sql_query:
        print(f"\nGenerated SQL Query:\n{sql_query}")

        execution_result = execute_query(sql_query)

        if execution_result:
            print("\nQuery Results:")
            for row in execution_result["results"]:
                print(row)

            print(f"\nOptimization Tips:\n{execution_result['optimization_tips']}")
        else:
            print("No results found or error executing query.")
    else:
        print("Failed to generate SQL query.")
        