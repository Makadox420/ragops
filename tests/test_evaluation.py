from src.evaluate import evaluate
from src.release_gate import gate


def test_evaluation_and_release_gate():
    report = evaluate()
    assert len(report["cases"]) == 7
    decision = gate()
    assert decision["release"] is True
