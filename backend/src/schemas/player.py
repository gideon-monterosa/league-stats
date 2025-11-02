"""Player schemas."""
from datetime import datetime
from uuid import UUID
from pydantic import BaseModel, Field


class PlayerBase(BaseModel):
    """Base player schema."""

    summoner_name: str = Field(..., min_length=1, max_length=255)
    region: str = Field(..., min_length=2, max_length=10)


class PlayerCreate(PlayerBase):
    """Player creation schema."""

    puuid: str = Field(..., min_length=78, max_length=78)
    summoner_level: int | None = None


class PlayerUpdate(BaseModel):
    """Player update schema."""

    summoner_name: str | None = None
    summoner_level: int | None = None


class PlayerStats(BaseModel):
    """Player statistics schema."""

    total_games: int
    wins: int
    losses: int
    win_rate: float
    avg_kills: float
    avg_deaths: float
    avg_assists: float
    favorite_champion: str | None = None


class Player(PlayerBase):
    """Player schema."""

    id: UUID
    puuid: str
    summoner_level: int | None
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class PlayerWithStats(Player):
    """Player with statistics schema."""

    stats: PlayerStats

    model_config = {"from_attributes": True}
