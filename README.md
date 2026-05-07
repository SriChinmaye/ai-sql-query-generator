# AI-Powered SQL Query Generator

An AI-powered full-stack tool that converts plain-language business questions 
into optimized SQL queries and executes them in real time.

Built to solve a real problem: non-technical users shouldn't need an analyst 
to answer simple data questions.

## Live Demo
> Streamlit UI → FastAPI Backend → LLM → Database → Results

## Features
- Natural language to SQL using LLMs (OpenAI / LLaMA via Ollama)
- Real-time SQL execution on connected databases
- Query optimization suggestions
- Interactive results visualization in Streamlit
- REST API backend with FastAPI endpoints
- Database-agnostic: supports PostgreSQL and MySQL

## Tech Stack
| Layer | Technology |
|---|---|
| Frontend | Streamlit |
| Backend | FastAPI, Python |
| AI/LLM | OpenAI API / Ollama (LLaMA) |
| ORM | SQLAlchemy |
| Databases | PostgreSQL, MySQL |
| API | REST, JSON |

## Architecture
User Input → Streamlit UI → FastAPI Backend → LLM (SQL Generation)
→ SQLAlchemy → Database → Results → Streamlit UI

## Installation
```bash
git clone https://github.com/SriChinmaye/ai-sql-query-generator.git
cd ai-sql-query-generator
pip install -r requirements.txt
```

## Usage
```bash
# Start the FastAPI backend
uvicorn main:app --reload

# Start the Streamlit frontend
streamlit run app.py
```

## Use Case
Designed for operations and finance teams who need quick data answers 
without writing SQL — reducing analyst bottlenecks and enabling 
self-service analytics.
