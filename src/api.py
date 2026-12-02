from __future__ import annotations

import time

from fastapi import FastAPI, Response
from prometheus_client import CONTENT_TYPE_LATEST, Counter, Histogram, generate_latest
from pydantic import BaseModel, Field

from .config import APP_VERSION, PROMPT_VERSION
from .service import RAGService

app = FastAPI(title="RAGOps Evaluation API", version=APP_VERSION)
service = RAGService()
REQUESTS = Counter("ragops_requests_total", "RAG requests", ["outcome"])
LATENCY = Histogram("ragops_latency_seconds", "RAG request latency")
RETRIEVAL_SCORE = Histogram("ragops_retrieval_score", "Top retrieval score")


class Query(BaseModel):
    question: str = Field(min_length=3, max_length=1000)


@app.get("/health")
def health() -> dict:
    return {"status": "healthy", "app_version": APP_VERSION, "prompt_version": PROMPT_VERSION}


@app.post("/answer")
def answer(query: Query) -> dict:
    started = time.perf_counter()
    result = service.answer(query.question)
    outcome = "refused" if result.get("refusal_reason") else "answered" if result["citations"] else "insufficient_context"
    REQUESTS.labels(outcome=outcome).inc()
    if "retrieval_score" in result:
        RETRIEVAL_SCORE.observe(result["retrieval_score"])
    LATENCY.observe(time.perf_counter() - started)
    return result


@app.get("/metrics")
def metrics() -> Response:
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)
