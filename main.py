# main.py - Copy this EXACTLY for GitHub/Render/Replit
import os
import time
from fastapi import FastAPI, HTTPException, Query
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
import uvicorn

app = FastAPI(title="🚀 Flipkart RAG API - Production Ready")

# Load model once
model = SentenceTransformer('all-MiniLM-L6-v2')

# Flipkart product docs (YOUR data)
docs = [
    "iPhone SE 2022: ₹19,999, 4.8⭐️, Best phone under ₹20k, 4GB RAM, iOS.",
    "Samsung Galaxy A14: ₹14,999, 4.5⭐️, Budget king, 5000mAh battery, Android.",
    "OnePlus Nord CE3: ₹21,999, 4.6⭐️, Fast charging 80W, 128GB storage.",
    "Shipping: Free over ₹500, 2-5 days delivery across India.",
    "Refund policy: 30 days, full amount with original packaging & receipt.",
    "Warranty: 1 year manufacturer, exchange within 7 days defective."
]

# Build FAISS index
    # Build FAISS index
embeddings = model.encode(docs, normalize_embeddings=True)
dimension = embeddings.shape[1]

...

def retrieve(query: str, k: int):
    """Internal helper: top-k nearest docs by cosine similarity."""
    query_embedding = model.encode([query], normalize_embeddings=True)
    scores, indices = index.search(query_embedding.astype("float32"), k)
    return [
        {"document": docs[i], "score": float(s)}
        for s, i in zip(scores[0], indices[0])
    ]

@app.get("/qa")
def search(
    query: str = Query(..., min_length=1, max_length=200),
    top_k: int = Query(1, ge=1, le=5),
):
    ...
    }
START_TIME = time.time()

EVAL_CASES = [
    {"query": "phone under 20k", "relevant": "iPhone SE 2022"},
    {"query": "battery life", "relevant": "5000mAh"},
    {"query": "refund", "relevant": "30 days"},
]

@app.get("/healthz")
def health_check():
    return {
        "status": "ok",
        "uptime_seconds": round(time.time() - START_TIME, 1),
        "docs_indexed": index.ntotal,
        "model": "all-MiniLM-L6-v2",
    }

@app.get("/evaluate")
def evaluation():
    """hit@1 on a small hand-written test set."""
    details, hits = [], 0
    for case in EVAL_CASES:
        top = retrieve(case["query"], 1)[0]
        hit = case["relevant"].lower() in top["document"].lower()
        hits += hit
        details.append({**case, "top_result": top["document"],
                        "score": round(top["score"], 3), "hit": hit})
    return {
        "metric": "hit@1",
        "accuracy": round(hits / len(EVAL_CASES), 3),
        "test_cases": len(EVAL_CASES),
        "details": details,
    }

