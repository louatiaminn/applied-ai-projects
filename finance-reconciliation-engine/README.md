# Finance Reconciliation Engine

Matches invoices to payments and flags amount, date and reference mismatches.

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
