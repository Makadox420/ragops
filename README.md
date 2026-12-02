# RAGOps Evaluation Platform

An evaluation-first LLMOps reference project for a source-grounded support assistant. It treats retrieval, prompts, safety policy, and release criteria as versioned production assets.

## Why this project matters

Many RAG demos stop at a chat interface. This project focuses on operational questions: Is retrieval relevant? Is every answer grounded? Did a new prompt regress quality? Is unsafe input rejected? Can a candidate version pass an automated release gate?

## Lifecycle

```mermaid
flowchart LR
  A[Versioned knowledge] --> B[Retriever]
  B --> C[Prompt contract]
  C --> D[Answer with citations]
  D --> E[Offline evaluation]
  E --> F{Release gate}
  F -->|Pass| G[Containerized API]
  G --> H[Metrics and monitoring]
```

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m src.evaluate
python -m src.release_gate
uvicorn src.api:app --reload
```

Open `http://127.0.0.1:8000/docs`. Metrics are exposed at `/metrics`.

## Evidence

- Versioned retrieval corpus and prompt contract
- Deterministic TF-IDF retrieval with source citations
- Injection and unsafe-medical-intent guardrails
- Offline evaluation for retrieval hit rate, groundedness, citation coverage, safety, and latency
- Regression-aware release gate with explicit thresholds
- FastAPI service with version headers and Prometheus metrics
- Docker, Kubernetes deployment assets, CI, and automated tests
- Optional provider adapter boundary for adding a hosted LLM later without changing evaluation contracts

## Responsible use

The included content is synthetic and educational. The service returns source-grounded informational answers and rejects requests for diagnosis or individualized treatment.
