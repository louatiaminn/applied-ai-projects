def rank_steps(steps):
    ranked=[]
    for s in steps:
        score=s.get("frequency",1)*2 - s.get("risk",1)*3 - s.get("effort",1)
        ranked.append({**s,"automation_score":score})
    return sorted(ranked,key=lambda x:x["automation_score"],reverse=True)
