# backend/db/core.py
from sqlmodel import SQLModel, create_engine, Session

# Use SQLite file locally. (Swap to Postgres later via env var)
DATABASE_URL = "sqlite:///db.sqlite"

engine = create_engine(DATABASE_URL, echo=False)

def get_session() -> Session:
    return Session(engine)

def init_db() -> None:
    # IMPORTANT: import models here so tables are registered
    from models import Product  # noqa: F401
    SQLModel.metadata.create_all(engine)
