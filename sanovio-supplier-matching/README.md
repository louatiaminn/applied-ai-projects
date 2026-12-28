# Supplier Matching Engine

Ranks suppliers against requirements with transparent scoring reasons.

Built as a tailored demo for SANOVIO. Scope is intentionally small and verifiable.

## Run

```bash
python app.py
python -m pytest -q
```

## Design

- Deterministic keyword evidence extraction
- Confidence score from matched evidence
- Review flags for empty, missing or low confidence input
- No external API calls
