def plan_job(segments):
    jobs=[]
    for s in segments:
        jobs.append({"text":s["text"][:200],"language":s.get("language","en"),"needs_review":len(s["text"])>180})
    return {"segments":jobs,"total":len(jobs)}
