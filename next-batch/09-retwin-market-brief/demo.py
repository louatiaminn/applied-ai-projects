def brief(prices):
    spread=max(prices)-min(prices)
    return {"spread":spread,"signal":"charge_low_discharge_high" if spread>50 else "wait"}
