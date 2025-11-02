"""Match database models."""
import uuid
from datetime import datetime
from sqlalchemy import Column, String, Integer, DateTime, Boolean, ForeignKey, BigInteger
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from ..core.database import Base


class Match(Base):
    """Match model."""

    __tablename__ = "matches"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    match_id = Column(String(50), unique=True, nullable=False, index=True)
    game_mode = Column(String(50))
    game_duration = Column(Integer)  # in seconds
    game_creation = Column(BigInteger)  # timestamp
    region = Column(String(10))
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    participants = relationship("MatchParticipant", back_populates="match")

    def __repr__(self):
        return f"<Match {self.match_id}>"


class MatchParticipant(Base):
    """Match participant model."""

    __tablename__ = "match_participants"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    match_id = Column(UUID(as_uuid=True), ForeignKey("matches.id"), nullable=False)
    player_id = Column(UUID(as_uuid=True), ForeignKey("players.id"), nullable=False)

    # Champion and position
    champion_id = Column(Integer, nullable=False)
    champion_name = Column(String(50))
    role = Column(String(20))
    lane = Column(String(20))

    # Game statistics
    kills = Column(Integer, default=0)
    deaths = Column(Integer, default=0)
    assists = Column(Integer, default=0)
    gold_earned = Column(Integer, default=0)
    total_damage_dealt = Column(Integer, default=0)
    total_damage_taken = Column(Integer, default=0)
    minions_killed = Column(Integer, default=0)
    vision_score = Column(Integer, default=0)
    won = Column(Boolean, default=False)

    # Relationships
    match = relationship("Match", back_populates="participants")
    player = relationship("Player", back_populates="match_participants")

    def __repr__(self):
        return f"<MatchParticipant {self.champion_name} - {self.kills}/{self.deaths}/{self.assists}>"
