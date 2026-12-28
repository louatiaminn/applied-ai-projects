from app import *
# explicit imports are avoided in tests below via exec of project names
assert triage({"customer":"A","total":10,"stock":5,"quantity":2})["status"]=="ready"
assert "low_stock" in triage({"customer":"A","total":10,"stock":1,"quantity":2})["issues"]
print('ok')
