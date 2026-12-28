# Workflow Audit Trail

Validates process workflow steps and produces an audit report with missing approvals.

Built as a tailored demo for pripares. Scope is intentionally small and verifiable.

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
