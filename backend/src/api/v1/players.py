"""Player API endpoints."""
from uuid import UUID
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import func

from ...models import Player, MatchParticipant
from ...schemas import (
    Player as PlayerSchema,
    PlayerCreate,
    PlayerUpdate,
    PlayerWithStats,
    PlayerStats,
)
from ..deps import get_database

router = APIRouter()


@router.get("/", response_model=list[PlayerSchema])
async def list_players(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_database),
):
    """List all tracked players.

    Args:
        skip: Number of records to skip.
        limit: Maximum number of records to return.
        db: Database session.

    Returns:
        List of players.
    """
    players = db.query(Player).offset(skip).limit(limit).all()
    return players


@router.get("/{player_id}", response_model=PlayerWithStats)
async def get_player(
    player_id: UUID,
    db: Session = Depends(get_database),
):
    """Get player details with statistics.

    Args:
        player_id: Player ID.
        db: Database session.

    Returns:
        Player with statistics.
    """
    player = db.query(Player).filter(Player.id == player_id).first()
    if not player:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Player not found",
        )

    # Calculate statistics
    participants = (
        db.query(MatchParticipant)
        .filter(MatchParticipant.player_id == player_id)
        .all()
    )

    if participants:
        total_games = len(participants)
        wins = sum(1 for p in participants if p.won)
        losses = total_games - wins
        win_rate = (wins / total_games * 100) if total_games > 0 else 0
        avg_kills = sum(p.kills for p in participants) / total_games
        avg_deaths = sum(p.deaths for p in participants) / total_games
        avg_assists = sum(p.assists for p in participants) / total_games

        # Find favorite champion
        champion_counts = {}
        for p in participants:
            champion_counts[p.champion_name or "Unknown"] = (
                champion_counts.get(p.champion_name or "Unknown", 0) + 1
            )
        favorite_champion = max(champion_counts, key=champion_counts.get) if champion_counts else None

        stats = PlayerStats(
            total_games=total_games,
            wins=wins,
            losses=losses,
            win_rate=round(win_rate, 2),
            avg_kills=round(avg_kills, 2),
            avg_deaths=round(avg_deaths, 2),
            avg_assists=round(avg_assists, 2),
            favorite_champion=favorite_champion,
        )
    else:
        stats = PlayerStats(
            total_games=0,
            wins=0,
            losses=0,
            win_rate=0,
            avg_kills=0,
            avg_deaths=0,
            avg_assists=0,
            favorite_champion=None,
        )

    return PlayerWithStats(**player.__dict__, stats=stats)


@router.post("/", response_model=PlayerSchema, status_code=status.HTTP_201_CREATED)
async def create_player(
    player: PlayerCreate,
    db: Session = Depends(get_database),
):
    """Create a new player to track.

    Args:
        player: Player data.
        db: Database session.

    Returns:
        Created player.
    """
    # Check if player already exists
    existing = db.query(Player).filter(Player.puuid == player.puuid).first()
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Player already exists",
        )

    db_player = Player(**player.model_dump())
    db.add(db_player)
    db.commit()
    db.refresh(db_player)

    return db_player


@router.patch("/{player_id}", response_model=PlayerSchema)
async def update_player(
    player_id: UUID,
    player_update: PlayerUpdate,
    db: Session = Depends(get_database),
):
    """Update player information.

    Args:
        player_id: Player ID.
        player_update: Updated player data.
        db: Database session.

    Returns:
        Updated player.
    """
    player = db.query(Player).filter(Player.id == player_id).first()
    if not player:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Player not found",
        )

    update_data = player_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(player, field, value)

    db.commit()
    db.refresh(player)

    return player


@router.delete("/{player_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_player(
    player_id: UUID,
    db: Session = Depends(get_database),
):
    """Delete a player.

    Args:
        player_id: Player ID.
        db: Database session.
    """
    player = db.query(Player).filter(Player.id == player_id).first()
    if not player:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Player not found",
        )

    db.delete(player)
    db.commit()
