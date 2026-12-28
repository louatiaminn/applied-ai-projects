# ESG Document Intelligence

Parses ESG disclosure text into structured metrics with evidence spans and confidence.

Built as a project project. Scope is intentionally small and verifiable.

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
