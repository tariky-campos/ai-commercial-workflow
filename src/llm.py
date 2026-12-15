import requests

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "qwen2.5:3b"


def consultar_llm(prompt, mensagem):
    resposta = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "messages": [
                {
                    "role": "system",
                    "content": prompt
                },
                {
                    "role": "user",
                    "content": mensagem
                }
            ],
            "stream": False,
            "options": {
                "temperature": 0.1
            }
        },
        timeout=120
    )

    resposta.raise_for_status()

    return resposta.json()["message"]["content"]