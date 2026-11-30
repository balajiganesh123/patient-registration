import os
from collections.abc import Generator
from sqlalchemy import Engine, create_engine
from sqlalchemy.orm import Session, sessionmaker
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL : str = os.environ["DATABASE_URL"]

engine : Engine = create_engine(DATABASE_URL, pool_pre_ping=True)

SessionLocal : sessionmaker[Session] = sessionmaker(autoflush=False, autocommit=False, bind=engine)

def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

