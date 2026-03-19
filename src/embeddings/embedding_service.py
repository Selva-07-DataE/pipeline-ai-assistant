import json
import numpy as np
from sentence_transformers import SentenceTransformer
from pathlib import Path


LOG_PATH = Path("data/processed_logs/structured_logs.json")
EMBEDDING_OUTPUT = Path("data/processed_logs/log_embeddings.npy")


model = SentenceTransformer("all-MiniLM-L6-v2")


def load_logs():
    with open(LOG_PATH, "r") as f:
        return json.load(f)


def generate_embeddings(logs):
    texts = [
        f"{log['error_type']} {log['error_message']}"
        for log in logs
    ]

    embeddings = model.encode(texts)

    return embeddings


def save_embeddings(embeddings):
    np.save(EMBEDDING_OUTPUT, embeddings)
    print(f"Saved embeddings to {EMBEDDING_OUTPUT}")


def main():
    logs = load_logs()
    embeddings = generate_embeddings(logs)
    save_embeddings(embeddings)


if __name__ == "__main__":
    main()