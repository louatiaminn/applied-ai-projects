def grounding(answer,sources):
    words={w.lower().strip(".,") for w in answer.split() if len(w)>3}
    src={w.lower().strip(".,") for s in sources for w in s.split()}
    return round(len(words & src)/max(len(words),1),3)
