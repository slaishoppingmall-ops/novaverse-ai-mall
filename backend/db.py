# backend/db.py
from sqlmodel import SQLModel, create_engine, Session

# SQLite database for local testing
engine = create_engine("sqlite:///mall.db", echo=False)

def init_db():
    """Create all database tables"""
    SQLModel.metadata.create_all(engine)

def get_session():
    """Provide a DB session"""
    with Session(engine) as session:
        yield session
