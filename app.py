from fastapi import FastAPI
from pydantic import BaseModel
from query_generator import generate_sql_query, execute_query

# Initialize FastAPI app
app = FastAPI()


# -------------------------------
# Request Models (FIXED DESIGN)
# -------------------------------

class NLRequest(BaseModel):
    query: str   # natural language input


class SQLRequest(BaseModel):
    sql: str     # generated SQL query


# -------------------------------
# Generate SQL Endpoint
# -------------------------------
@app.post("/generate_sql/")
async def generate_sql(request: NLRequest):
    """Generate SQL query from natural language input."""

    sql_query = generate_sql_query(request.query)

    if not sql_query:
        return {"error": "Could not generate SQL query."}

    return {"sql_query": sql_query}


# -------------------------------
# Execute SQL Endpoint
# -------------------------------
@app.post("/execute_sql/")
async def execute_sql(request: SQLRequest):
    """Execute the provided SQL query."""

    results = execute_query(request.sql)

    if results is None:
        return {"error": "Query execution failed."}

    return {
        "results": results["results"],
        "optimization_tips": results["optimization_tips"],
    }


# -------------------------------
# Optional: Single-step endpoint (BEST PRACTICE)
# -------------------------------
@app.post("/query/")
async def full_query(request: NLRequest):
    """End-to-end: NL → SQL → Execution"""

    sql_query = generate_sql_query(request.query)

    if not sql_query:
        return {"error": "SQL generation failed."}

    results = execute_query(sql_query)

    if results is None:
        return {"error": "Execution failed."}

    return {
        "sql_query": sql_query,
        "results": results["results"],
        "optimization_tips": results["optimization_tips"],
    }


# -------------------------------
# Run server
# -------------------------------
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)