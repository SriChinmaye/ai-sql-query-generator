# AI Powered SQL Query Generator

An AI-powered system that converts natural language queries into SQL and executes them using a full-stack pipeline.

---

## Features

- Convert natural language to SQL using LLMs (LLaMA / OpenAI compatible)
- Execute SQL queries on a connected database
- Show query results in a Streamlit UI
- Provide query optimization suggestions
- REST API backend using FastAPI

---

## Architecture

Streamlit UI → FastAPI Backend → LLM (SQL Generation) → Database Engine → Results

---

## Tech Stack

- Python
- FastAPI
- Streamlit
- SQLAlchemy
- LLM (Ollama / OpenAI)
- PostgreSQL / MySQL support
- Requests

---

## Installation

```bash
git clone https://github.com/YOUR_USERNAME/ai-sql-query-generator.git
cd ai-sql-query-generator
pip install -r requirements.txt
