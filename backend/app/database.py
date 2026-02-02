import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy.exc import SQLAlchemyError
from fastapi import HTTPException, status

from .config import settings

# Create the SQLAlchemy engine
# The `pool_pre_ping=True` option helps in handling stale connections.
engine = create_engine(settings.DATABASE_URL, pool_pre_ping=True)

# Create a SessionLocal class to get a database session
# `autocommit=False` means changes aren't committed until .commit() is called.
# `autoflush=False` means objects aren't flushed to the database until .flush() or .commit() is called.
# `bind=engine` connects the session to our database engine.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Create a declarative base for our models
Base = declarative_base()
:
def create_db_and_tables():
    """Creates all database tables defined in Base metadata."""
    try:
        Base.metadata.create_all(engine)
    except SQLAlchemyError as e:
        print(f"Error creating database tables: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Database initialization failed: {e}"
        )

def get_db():
    """Dependency that provides a database session for each request."""
    db = SessionLocal():
    try:
        yield db
    finally:
        db.close()
