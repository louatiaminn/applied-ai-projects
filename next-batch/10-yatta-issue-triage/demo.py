def triage(issue):
    sev="high" if any(w in issue.lower() for w in ["crash","data loss","security"]) else "normal"
    area="frontend" if "react" in issue.lower() else "backend" if "python" in issue.lower() else "general"
    return {"severity":sev,"area":area}
