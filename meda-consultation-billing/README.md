# Consultation Note to Billing Codes

Maps consultation notes to billing code suggestions with matched evidence and review flags.

Built as a tailored demo for meda. Scope is intentionally small and verifiable.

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
