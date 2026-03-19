# AI Pipeline Troubleshooting Assistant 🚀

## 📌 Overview
This project builds an AI-powered system that diagnoses data pipeline failures using logs.

It simulates real-world Data Engineering scenarios where engineers troubleshoot Spark, Delta, Kafka, and ETL pipeline issues.

---

## 🎯 Problem Statement
Data engineers spend significant time manually analyzing logs to identify root causes of pipeline failures.

This project automates that process by:
- Retrieving similar past failures
- Explaining root causes using AI
- Suggesting actionable fixes

---

## 🧠 Features
- 🔍 Semantic search using embeddings
- ⚡ FAISS vector database for fast retrieval
- 🔀 Hybrid retrieval (vector + keyword search)
- 🎯 Re-ranking for improved accuracy
- 🛡️ Similarity threshold to avoid hallucinations
- 🤖 Local LLM (Qwen via Ollama)
- 🚀 FastAPI backend for real-time inference

---

## 🏗️ Architecture
User Query
↓
Hybrid Retrieval (FAISS + TF-IDF)
↓
Re-ranking
↓
Similarity Filter
↓
RAG (Context Injection)
↓
LLM (Qwen)
↓
AI Diagnosis


---

## 🧰 Tech Stack
- Python
- FAISS
- Sentence Transformers
- Scikit-learn (TF-IDF)
- FastAPI
- Ollama (Qwen LLM)

---

## 🔥 Example API

### Endpoint
POST /diagnose

### Request
```json
{
  "query": "spark executor lost"
}
```

### Response
```
{
  "root_cause": "Executor killed by YARN due to insufficient resources",
  "recommended_fixes": [
    "Increase executor memory",
    "Check cluster resource allocation",
    "Optimize workload"
  ]
}
```

### How to run
pip install -r requirements.txt
uvicorn src.api.app:app --reload

Open:
http://127.0.0.1:8000/docs


### Project Structure
src/
 ├── ingestion/
 ├── embeddings/
 ├── retrieval/
 ├── rag/
 ├── api/
 └── utils/


 🚀 Future Improvements

Databricks + Delta Lake integration
MLflow tracking
Streamlit UI
Agent-based troubleshooting

💡 Key Learnings

Built an end-to-end RAG system
Implemented hybrid retrieval and re-ranking
Integrated local LLM for intelligent reasoning
Designed production-style AI architecture


## 📸 Demo

![UI Demo](assets/ui-demo.png)
