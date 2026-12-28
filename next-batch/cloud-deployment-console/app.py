def validate(cfg):
    issues=[]
    if not cfg.get("healthcheck"): issues.append("missing_healthcheck")
    if cfg.get("port") in (22,5432,6379): issues.append("sensitive_port_exposed")
    for k in cfg.get("required_env",[]):
        if k not in cfg.get("env",{}): issues.append(f"missing_env:{k}")
    return {"ok":not issues,"issues":issues}
