"""Match API endpoints."""
from uuid import UUID
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from ...models import Match, MatchParticipant
from ...schemas import Match as MatchSchema, MatchWithParticipants
from ..deps import get_database

router = APIRouter()


@router.get("/", response_model=list[MatchSchema])
async def list_matches(
    skip: int = 0,
    limit: int = 50,
    db: Session = Depends(get_database),
):
    """List all matches.

    Args:
        skip: Number of records to skip.
        limit: Maximum number of records to return.
        db: Database session.

    Returns:
        List of matches.
    """
    matches = (
        db.query(Match)
        .order_by(Match.created_at.desc())
        .offset(skip)
        .limit(limit)
        .all()
    )
    return matches


@router.get("/recent", response_model=list[MatchWithParticipants])
async def get_recent_matches(
    limit: int = 10,
    db: Session = Depends(get_database),
):
    """Get recent matches with participants.

    Args:
        limit: Maximum number of matches to return.
        db: Database session.

    Returns:
        List of recent matches with participants.
    """
    matches = (
        db.query(Match)
        .order_by(Match.created_at.desc())
        .limit(limit)
        .all()
    )
    return matches


@router.get("/{match_id}", response_model=MatchWithParticipants)
async def get_match(
    match_id: UUID,
    db: Session = Depends(get_database),
):
    """Get match details with participants.

    Args:
        match_id: Match ID.
        db: Database session.

    Returns:
        Match with participants.
    """
    match = db.query(Match).filter(Match.id == match_id).first()
    if not match:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Match not found",
        )

    return match
