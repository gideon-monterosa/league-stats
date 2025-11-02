"""Match schemas."""
from datetime import datetime
from uuid import UUID
from pydantic import BaseModel


class MatchParticipantBase(BaseModel):
    """Base match participant schema."""

    champion_id: int
    champion_name: str | None = None
    role: str | None = None
    lane: str | None = None
    kills: int = 0
    deaths: int = 0
    assists: int = 0
    gold_earned: int = 0
    total_damage_dealt: int = 0
    total_damage_taken: int = 0
    minions_killed: int = 0
    vision_score: int = 0
    won: bool = False


class MatchParticipantCreate(MatchParticipantBase):
    """Match participant creation schema."""

    match_id: UUID
    player_id: UUID


class MatchParticipant(MatchParticipantBase):
    """Match participant schema."""

    id: UUID
    match_id: UUID
    player_id: UUID

    model_config = {"from_attributes": True}


class MatchBase(BaseModel):
    """Base match schema."""

    match_id: str
    game_mode: str | None = None
    game_duration: int | None = None
    game_creation: int | None = None
    region: str | None = None


class MatchCreate(MatchBase):
    """Match creation schema."""

    pass


class Match(MatchBase):
    """Match schema."""

    id: UUID
    created_at: datetime

    model_config = {"from_attributes": True}


class MatchWithParticipants(Match):
    """Match with participants schema."""

    participants: list[MatchParticipant]

    model_config = {"from_attributes": True}
