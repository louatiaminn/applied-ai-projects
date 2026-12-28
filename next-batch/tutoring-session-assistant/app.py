def summarise(lines):
    topics=[l.split(":",1)[1].strip() for l in lines if l.lower().startswith("topic:")]
    mistakes=[l.split(":",1)[1].strip() for l in lines if l.lower().startswith("mistake:")]
    return {"topics":topics,"mistakes":mistakes,"next_tasks":[f"Practice {m}" for m in mistakes]}
