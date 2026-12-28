def triage(order):
    issues=[]
    if not order.get("customer"): issues.append("missing_customer")
    if order.get("total",0) <= 0: issues.append("invalid_total")
    if order.get("stock",0) < order.get("quantity",0): issues.append("low_stock")
    return {"status":"review" if issues else "ready","issues":issues,"next_agent":"human" if issues else "fulfilment"}
