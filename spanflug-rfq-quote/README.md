# RFQ Quote Assistant

Turns a manufacturing RFQ into a structured quote estimate with cost drivers.

Built as a tailored demo for Spanflug. Scope is intentionally small and verifiable.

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
