from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv
import os

load_dotenv()

URL = os.getenv("DATABASE_URL")

if URL is None:
    raise ValueError("DATABASE_URL is not set")

engine = create_engine(URL)
SessionLocal = sessionmaker(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()