from sqlalchemy import create_engine
from sqlalchemy_utils import database_exists, create_database
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from .config import sett

SQLALCHEMY_DATABASE_URL = "".join([
    "postgresql+psycopg2://",
    sett.db_user,
    ":",
    sett.db_pass,
    "@",
    sett.db_host,
    ":",
    sett.db_port,
    "/",
    sett.db_name,
    "?sslmode=require"
])

engine = create_engine(SQLALCHEMY_DATABASE_URL)

if not database_exists(SQLALCHEMY_DATABASE_URL):
    create_database(SQLALCHEMY_DATABASE_URL)
    
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

# Dependecy
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()