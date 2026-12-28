def score(s):
    points=sum([s.get("ai_core",False)*2,s.get("revenue",False)*2,s.get("technical_founder",False)])
    return {"score":points,"review":points>=4}
