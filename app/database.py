from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from dotenv import load_dotenv
import os
from .logger import logger

# Load environment variables from .env file
load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

# Define Base outside the try block so models can always import it
Base = declarative_base()

# Initialize engine and sessionmaker
engine = None
SessionLocal = None

try:
    if not DATABASE_URL:
        raise ValueError("DATABASE_URL not found in environment variables")
        
    # Create engine - SQLAlchemy 1.4 style (future=False)
    engine = create_engine(DATABASE_URL, future=False)
    
    SessionLocal = sessionmaker(
        autocommit=False, 
        autoflush=False, 
        bind=engine
    )
    
    logger.info("Database engine initialized successfully (SQLAlchemy 1.4)")
    
except Exception as e:
    logger.error(f"Database initialization error: {e}")
    # We don't raise here so the app can still start (for docs/etc), 
    # but actual DB calls will fail.

# Dependency to get DB session
def get_db():
    if SessionLocal is None:
        logger.error("SessionLocal is not initialized. Check database connection.")
        return
        
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()