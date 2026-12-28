ALLOWED={"search","read_doc","create_draft"}
def check(tool,args):
    ok=tool in ALLOWED and "password" not in str(args).lower()
    return {"allowed":ok,"audit":{"tool":tool,"decision":"allow" if ok else "block"}}
