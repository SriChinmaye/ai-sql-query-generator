import requests

response = requests.post(
    "http://localhost:11434/api/generate",
    json={
        "model": "llama3",
        "prompt": "Generate SQL: show users older than 30",
        "stream": False
    }
)

print(response.json()["response"])