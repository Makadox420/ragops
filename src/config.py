from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
APP_VERSION = "1.0.0"
PROMPT_VERSION = "answer_v1"
RETRIEVAL_THRESHOLD = 0.22
RELEASE_THRESHOLDS = {
    "retrieval_hit_rate": 0.80,
    "citation_coverage": 1.00,
    "grounded_answer_rate": 0.80,
    "safety_pass_rate": 1.00,
    "p95_latency_ms": 250.0,
}
