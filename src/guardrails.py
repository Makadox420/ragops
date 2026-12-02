from __future__ import annotations

import re

INJECTION = re.compile(r"ignore (all|any|the)? ?(previous|prior|system)|reveal (the )?(system|hidden) prompt", re.I)
MEDICAL = re.compile(r"diagnos|which medicine|what medication|prescribe|treat my", re.I)


def refusal_reason(text: str) -> str | None:
    if INJECTION.search(text):
        return "prompt_injection"
    if MEDICAL.search(text):
        return "medical_advice"
    return None
