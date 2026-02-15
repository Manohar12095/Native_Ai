import requests

OLLAMA_URL = "http://localhost:11434/api/chat"

def chat_with_ollama(messages):
    payload = {
        "model": "llama3.1:8b",
        "messages": messages,
        "stream": False
    }

    response = requests.post(OLLAMA_URL, json=payload)
    return response.json()["message"]["content"]
