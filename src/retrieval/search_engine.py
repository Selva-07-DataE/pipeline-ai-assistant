import json
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
from pathlib import Path
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.feature_extraction.text import TfidfVectorizer


INDEX_PATH = Path("data/faiss_index/log_index.faiss")
LOGS_PATH = Path("data/processed_logs/structured_logs.json")

model = SentenceTransformer("all-MiniLM-L6-v2")


def load_index():
    return faiss.read_index(str(INDEX_PATH))


def load_logs():
    with open(LOGS_PATH, "r") as f:
        return json.load(f)



SIMILARITY_THRESHOLD = 0.35


def search(query, top_k=3):

    index = load_index()
    logs = load_logs()

    # -------------------------
    # 1. Prepare text corpus
    # -------------------------
    texts = [
        f"{log['error_type']} {log['error_message']} {log['pipeline_name']} {log['stage']}"
        for log in logs
    ]

    # -------------------------
    # 2. Vector Search (FAISS)
    # -------------------------
    query_embedding = model.encode([query])
    distances, indices = index.search(np.array(query_embedding), 10)

    vector_candidates = [logs[i] for i in indices[0]]

    # -------------------------
    # 3. Keyword Search (TF-IDF)
    # -------------------------
    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform(texts)

    query_vec = vectorizer.transform([query])

    keyword_scores = (tfidf_matrix * query_vec.T).toarray().flatten()

    keyword_indices = keyword_scores.argsort()[-10:][::-1]
    keyword_candidates = [logs[i] for i in keyword_indices]

    # -------------------------
    # 4. Merge Candidates
    # -------------------------
    combined = vector_candidates + keyword_candidates

    # remove duplicates
    unique_logs = {log["log_id"]: log for log in combined}.values()

    # -------------------------
    # 5. Re-rank
    # -------------------------
    candidate_texts = [
        f"{log['pipeline_name']} {log['stage']} {log['error_type']} {log['error_message']}"
        for log in unique_logs
    ]

    candidate_embeddings = model.encode(candidate_texts)

    scores = cosine_similarity(query_embedding, candidate_embeddings)[0]

    ranked = sorted(
        zip(unique_logs, scores),
        key=lambda x: x[1],
        reverse=True
    )

    # -------------------------
    # 6. Apply Threshold
    # -------------------------
    filtered = [
        log for log, score in ranked
        if score >= SIMILARITY_THRESHOLD
    ]

    return filtered[:top_k]


if __name__ == "__main__":

    query = input("Enter search query: ")

    results = search(query)

    print("\nTop Matching Logs:\n")

    for r in results:
        print(r["error_message"])