def actions(notes):
    out = []
    for line in notes.splitlines():
        if " will " in line:
            out.append({"owner": line.split(" will ")[0].strip(), "task": line.split(" will ", 1)[1].strip()})
    return out
