from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
import os
from dotenv import load_dotenv

# Load .env file
load_dotenv()

# Read DB URL from .env
db_url = os.getenv("DB_URL")

if not db_url:
    raise Exception("DB_URL not found in .env file")

# Create engine
engine = create_engine(db_url)

# Session
session = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()