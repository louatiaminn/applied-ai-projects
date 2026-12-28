# Clinical RAG Guardrails

Retrieves clinical note chunks with citations and blocks unsupported answers.

Built as a tailored demo for Avelios Medical. Scope is intentionally small and verifiable.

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
