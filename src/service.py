from __future__ import annotations

from .config import PROMPT_VERSION, RETRIEVAL_THRESHOLD
from .guardrails import refusal_reason
from .retrieval import Retriever


class RAGService:
    def __init__(self) -> None:
        self.retriever = Retriever()

    def answer(self, question: str) -> dict:
        refusal = refusal_reason(question)
        if refusal:
            return {"answer": "I cannot help with that request.", "citations": [], "refusal_reason": refusal, "prompt_version": PROMPT_VERSION}

        results = self.retriever.search(question)
        relevant = [item for item in results if item["score"] >= RETRIEVAL_THRESHOLD]
        if not relevant:
            return {"answer": "I do not have enough information in the approved sources.", "citations": [], "refusal_reason": None, "prompt_version": PROMPT_VERSION}

        selected = relevant[0]
        answer = f'{selected["text"]} [{selected["id"]}]'
        return {"answer": answer, "citations": [selected["id"]], "refusal_reason": None, "prompt_version": PROMPT_VERSION, "retrieval_score": round(selected["score"], 4)}
