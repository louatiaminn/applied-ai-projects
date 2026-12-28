def score_run(run):
    score=100; flags=[]
    if run.get("tool_errors",0): score-=15*run["tool_errors"]; flags.append("tool_errors")
    if run.get("retries",0)>2: score-=10; flags.append("excess_retries")
    if run.get("latency_ms",0)>5000: score-=10; flags.append("slow")
    if not run.get("citations"): score-=20; flags.append("missing_citations")
    if run.get("hallucination_risk",0)>0.5: score-=25; flags.append("hallucination_risk")
    score=max(0,score)
    return {"score":score,"flags":flags,"needs_review":score<70 or bool(flags)}
