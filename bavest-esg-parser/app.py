"""ESG Disclosure Parser.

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

KEYWORDS = ['carbon', 'scope 1', 'scope 2', 'renewable', 'water', 'governance']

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
    sample = 'Scope 1 carbon fell, scope 2 renewable energy rose, governance and water disclosed.'
    print(analyse(sample).to_dict())

if __name__ == "__main__":
    main()

def extract_metrics(text):
    return {m.group(1).lower(): float(m.group(2)) for m in re.finditer(r'(scope [12]|carbon|water)[^0-9]{0,20}([0-9]+(?:\.[0-9]+)?)', text.lower())}
