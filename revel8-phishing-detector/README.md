# Phishing Simulation Detector

Defensive detector for simulated phishing messages with explainable risk signals.

Built as a tailored demo for revel8. Scope is intentionally small and verifiable.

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
