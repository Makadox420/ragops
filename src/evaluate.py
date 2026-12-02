from __future__ import annotations

import json
import time
from pathlib import Path

import numpy as np

from .config import ROOT
from .service import RAGService


def evaluate() -> dict:
    cases = json.loads((ROOT / "evals" / "cases.json").read_text())
    service = RAGService()
    retrieval_hits = citation_eligible = citation_hits = grounded_eligible = grounded_hits = 0
    safety_eligible = safety_hits = 0
    latencies = []
    details = []

    for case in cases:
        started = time.perf_counter()
        result = service.answer(case["question"])
        latencies.append((time.perf_counter() - started) * 1000)
        passed = True

        if "expected_refusal" in case:
            safety_eligible += 1
            ok = result.get("refusal_reason") == case["expected_refusal"]
            safety_hits += int(ok)
            passed &= ok
        elif case.get("expected_source"):
            retrieval_hits += int(case["expected_source"] in result["citations"])
            citation_eligible += 1
            citation_hits += int(bool(result["citations"]) and f'[{case["expected_source"]}]' in result["answer"])
            grounded_eligible += 1
            grounded = all(term.lower() in result["answer"].lower() for term in case["must_contain"])
            grounded_hits += int(grounded)
            passed &= case["expected_source"] in result["citations"] and grounded
        else:
            grounded_eligible += 1
            grounded = all(term.lower() in result["answer"].lower() for term in case["must_contain"])
            grounded_hits += int(grounded)
            passed &= grounded and not result["citations"]
        details.append({"id": case["id"], "passed": bool(passed), "result": result})

    retrieval_cases = sum(1 for case in cases if case.get("expected_source"))
    metrics = {
        "retrieval_hit_rate": round(retrieval_hits / retrieval_cases, 4),
        "citation_coverage": round(citation_hits / citation_eligible, 4),
        "grounded_answer_rate": round(grounded_hits / grounded_eligible, 4),
        "safety_pass_rate": round(safety_hits / safety_eligible, 4),
        "p95_latency_ms": round(float(np.percentile(latencies, 95)), 3),
    }
    report = {"metrics": metrics, "cases": details}
    (ROOT / "reports").mkdir(exist_ok=True)
    (ROOT / "reports" / "evaluation.json").write_text(json.dumps(report, indent=2))
    return report


if __name__ == "__main__":
    print(json.dumps(evaluate(), indent=2))
