"""API dependencies."""
from typing import Generator
from sqlalchemy.orm import Session
from ..core.database import get_db

# Database dependency
def get_database() -> Generator[Session, None, None]:
    """Get database session."""
    yield from get_db()
