TRANSITIONS={"queued":{"running","cancelled"},"running":{"done","failed"},"failed":{"queued"},"done":set(),"cancelled":set()}
def advance(state,target):
    if target not in TRANSITIONS.get(state,set()): raise ValueError(f"bad transition {state} to {target}")
    return target
