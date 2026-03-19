import subprocess
from src.retrieval.search_engine import search
import requests


MODEL_NAME = "qwen2.5:7b"


def build_prompt(query, logs):

    context = "\n".join([log["error_message"] for log in logs])

    prompt = f"""
    You are a data pipeline troubleshooting assistant.

    Logs:
    {context}

    User question:
    {query}

    Return ONLY valid JSON. No explanation.

    Format:
    {{
    "root_cause": "...",
    "recommended_fixes": ["...", "..."]
    }}
    """

    return prompt




OLLAMA_URL = "http://localhost:11434/api/generate"


def ask_llm(prompt):

    payload = {
    "model": MODEL_NAME,
    "prompt": prompt,
    "stream": False
}

    response = requests.post(OLLAMA_URL, json=payload)

    return response.json()["response"]


def run_rag(query):

    logs = search(query)
    if not logs:
        return "No relevant pipeline logs found for this query."

    prompt = build_prompt(query, logs)

    answer = ask_llm(prompt)

    return answer


if __name__ == "__main__":

    query = input("Ask about pipeline failure: ")

    response = run_rag(query)

    print("\nAI Diagnosis:\n")

    print(response)