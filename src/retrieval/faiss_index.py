import faiss
import numpy as np
from pathlib import Path


EMBEDDINGS_PATH = Path("data/processed_logs/log_embeddings.npy")
FAISS_INDEX_PATH = Path("data/faiss_index/log_index.faiss")


def create_faiss_index():

    embeddings = np.load(EMBEDDINGS_PATH)

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatL2(dimension)

    index.add(embeddings)

    Path("data/faiss_index").mkdir(parents=True, exist_ok=True)

    faiss.write_index(index, str(FAISS_INDEX_PATH))

    print(f"FAISS index saved → {FAISS_INDEX_PATH}")


if __name__ == "__main__":
    create_faiss_index()