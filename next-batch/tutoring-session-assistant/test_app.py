from app import summarise
def test_summary():
    r=summarise(["Topic: fractions","Mistake: common denominator"]); assert r["next_tasks"]
