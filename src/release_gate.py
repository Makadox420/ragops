from __future__ import annotations

import json

from .config import RELEASE_THRESHOLDS, ROOT
from .evaluate import evaluate


def gate() -> dict:
    path = ROOT / "reports" / "evaluation.json"
    report = json.loads(path.read_text()) if path.exists() else evaluate()
    metrics = report["metrics"]
    checks = {
        key: metrics[key] <= threshold if key == "p95_latency_ms" else metrics[key] >= threshold
        for key, threshold in RELEASE_THRESHOLDS.items()
    }
    result = {"release": all(checks.values()), "checks": checks, "metrics": metrics, "thresholds": RELEASE_THRESHOLDS}
    (ROOT / "reports" / "release_gate.json").write_text(json.dumps(result, indent=2))
    return result


if __name__ == "__main__":
    result = gate()
    print(json.dumps(result, indent=2))
    raise SystemExit(0 if result["release"] else 1)
