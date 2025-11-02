"""API v1 routes."""
from fastapi import APIRouter
from .players import router as players_router
from .matches import router as matches_router

api_router = APIRouter()

api_router.include_router(players_router, prefix="/players", tags=["players"])
api_router.include_router(matches_router, prefix="/matches", tags=["matches"])
