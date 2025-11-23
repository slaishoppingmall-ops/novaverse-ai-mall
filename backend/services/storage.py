from pathlib import Path

def to_public(p: Path) -> str:

    # If you already serve /static via StaticFiles, this is enough:

    rel = p.as_posix().split("/static/", 1)[1]

    return f"/static/{rel}"

