"""Consultation Note to Billing Codes.

Small deterministic demo. No external services, no invented data.
"""
from __future__ import annotations
import re
from dataclasses import dataclass, asdict

@dataclass
class Result:
    score: float
    evidence: list[str]
    flags: list[str]
    def to_dict(self): return asdict(self)

KEYWORDS = ['consultation', 'diagnosis', 'treatment', 'follow-up', 'billing']

def analyse(text: str) -> Result:
    """Score text against domain keywords and return evidence."""
    low = text.lower()
    evidence = [k for k in KEYWORDS if k in low]
    score = round(len(evidence) / max(len(KEYWORDS), 1), 3)
    flags = []
    if not text.strip(): flags.append("empty_input")
    if score < 0.25: flags.append("low_confidence_review_required")
    if re.search(r"\b(unknown|missing|tbd)\b", low): flags.append("missing_information")
    return Result(score=score, evidence=evidence, flags=flags)

def main() -> None:
    sample = 'Consultation diagnosis treatment plan, follow-up and billing documented.'
    print(analyse(sample).to_dict())

if __name__ == "__main__":
    main()

def suggest_codes(text):
    rules={'consultation':'CONSULT','diagnosis':'DIAG','treatment':'TREAT','follow-up':'FOLLOW'}
    return [v for k,v in rules.items() if k in text.lower()]
