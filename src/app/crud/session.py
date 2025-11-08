from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

import os
from dotenv import load_dotenv
load_dotenv()

engine = create_engine(
    os.getenv("DATABASE_URL"), # type: ignore
    connect_args={"check_same_thread": False},
    echo=True
)

SessionLocal = sessionmaker(bind=engine, autoflush=False)

def get_db():
    """FastAPI dependency that yields DB session."""
    
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
