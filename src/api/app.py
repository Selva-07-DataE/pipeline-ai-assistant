from fastapi import FastAPI
from pydantic import BaseModel
from src.rag.rag_engine import run_rag
import json

app = FastAPI()


# Request model
class QueryRequest(BaseModel):
    query: str


# Response endpoint

@app.post("/diagnose")
def diagnose(request: QueryRequest):

    result = run_rag(request.query)

    try:
        parsed = json.loads(result)
    except:
        parsed = {"raw_output": result}

    return {
        "query": request.query,
        "diagnosis": parsed
    }


# Health check
@app.get("/")
def home():
    return {"message": "AI Pipeline Assistant is running"}