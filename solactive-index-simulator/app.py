"""Index Simulator.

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

KEYWORDS = ['weight', 'constituent', 'rebalance', 'cap', 'turnover']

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
    sample = 'Constituent weight cap rebalance turnover report.'
    print(analyse(sample).to_dict())

if __name__ == "__main__":
    main()

def capped_weights(values, cap=0.4):
    total=sum(values.values()) or 1
    return {k: round(min(v/total, cap),4) for k,v in values.items()}
