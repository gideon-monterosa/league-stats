"""Player database model."""
import uuid
from datetime import datetime
from sqlalchemy import Column, String, Integer, DateTime
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from ..core.database import Base


class Player(Base):
    """Player model."""

    __tablename__ = "players"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    puuid = Column(String(78), unique=True, nullable=False, index=True)
    summoner_name = Column(String(255), nullable=False)
    summoner_level = Column(Integer)
    region = Column(String(10), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    match_participants = relationship("MatchParticipant", back_populates="player")

    def __repr__(self):
        return f"<Player {self.summoner_name} ({self.region})>"
