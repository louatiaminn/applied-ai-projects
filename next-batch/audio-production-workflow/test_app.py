from app import plan_job
def test_plan():
    r=plan_job([{"text":"hello","language":"en"}]); assert r["total"]==1
