from app import score_run
def test_good_run():
    r=score_run({"tool_errors":0,"retries":1,"latency_ms":900,"citations":["doc1"],"hallucination_risk":0.1})
    assert r["score"]==100 and not r["needs_review"]
def test_bad_run():
    r=score_run({"tool_errors":2,"retries":5,"latency_ms":9000,"citations":[],"hallucination_risk":0.9})
    assert r["score"]<70 and r["needs_review"]
