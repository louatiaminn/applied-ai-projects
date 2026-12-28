# Pharmacy Paperwork Agent

Extracts prescription fields and checks completeness before pharmacist review.

Built as a tailored demo for Sanvivo. Scope is intentionally small and verifiable.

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
