import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

DATABASE_URL = os.environ.get('DATABASE_URL') or (
    f"postgresql://{os.environ.get('POSTGRES_USER','yt_user')}:{os.environ.get('POSTGRES_PASSWORD','yt_pass')}@{os.environ.get('POSTGRES_HOST','db')}:{os.environ.get('POSTGRES_PORT',5432)}/{os.environ.get('POSTGRES_DB','yt_manager_db')}"
)
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
