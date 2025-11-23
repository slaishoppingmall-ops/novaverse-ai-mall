# mock undertone from filename to unblock flow
def detect_undertone(filename:str)->str:
    keys={"cool":"cool","warm":"warm","neutral":"neutral"}
    for k in keys:
        if k in filename.lower(): return k
    return "neutral"