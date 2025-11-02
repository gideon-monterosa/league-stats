"""Data collection service."""
import logging
from typing import List
from sqlalchemy.orm import Session

from ..collectors.riot_client import RiotAPIClient
from ..models import Player, Match, MatchParticipant
from ..core.config import settings

logger = logging.getLogger(__name__)


class CollectorService:
    """Service for collecting League of Legends data."""

    def __init__(self, db: Session):
        """Initialize collector service.

        Args:
            db: Database session.
        """
        self.db = db
        self.riot_client = RiotAPIClient()

    async def collect_player_matches(self, player: Player) -> int:
        """Collect matches for a player.

        Args:
            player: Player to collect matches for.

        Returns:
            Number of new matches collected.
        """
        logger.info(f"Collecting matches for player: {player.summoner_name}")

        try:
            # Determine regional routing based on platform region
            regional_routing = self._get_regional_routing(player.region)

            # Get match IDs
            match_ids = await self.riot_client.get_match_ids_by_puuid(
                player.puuid,
                region=regional_routing,
                count=settings.max_matches_per_player,
            )

            new_matches = 0

            for match_id in match_ids:
                # Check if match already exists
                existing_match = (
                    self.db.query(Match).filter(Match.match_id == match_id).first()
                )

                if existing_match:
                    logger.debug(f"Match {match_id} already exists, skipping")
                    continue

                # Fetch match details
                match_data = await self.riot_client.get_match(match_id, region=regional_routing)

                # Store match
                await self._store_match(match_data, player)
                new_matches += 1

            logger.info(
                f"Collected {new_matches} new matches for {player.summoner_name}"
            )
            return new_matches

        except Exception as e:
            logger.error(f"Error collecting matches for {player.summoner_name}: {e}")
            return 0

    async def _store_match(self, match_data: dict, player: Player):
        """Store match data in database.

        Args:
            match_data: Match data from Riot API.
            player: Player who participated in the match.
        """
        info = match_data.get("info", {})
        metadata = match_data.get("metadata", {})

        # Create match record
        match = Match(
            match_id=metadata.get("matchId"),
            game_mode=info.get("gameMode"),
            game_duration=info.get("gameDuration"),
            game_creation=info.get("gameCreation"),
            region=player.region,
        )
        self.db.add(match)
        self.db.flush()  # Get match ID

        # Process participants
        participants = info.get("participants", [])

        for participant_data in participants:
            participant_puuid = participant_data.get("puuid")

            # Find or create player for participant
            participant_player = (
                self.db.query(Player)
                .filter(Player.puuid == participant_puuid)
                .first()
            )

            if not participant_player:
                # Create placeholder player
                participant_player = Player(
                    puuid=participant_puuid,
                    summoner_name=participant_data.get("summonerName", "Unknown"),
                    region=player.region,
                )
                self.db.add(participant_player)
                self.db.flush()

            # Create match participant record
            match_participant = MatchParticipant(
                match_id=match.id,
                player_id=participant_player.id,
                champion_id=participant_data.get("championId"),
                champion_name=participant_data.get("championName"),
                role=participant_data.get("role"),
                lane=participant_data.get("lane"),
                kills=participant_data.get("kills", 0),
                deaths=participant_data.get("deaths", 0),
                assists=participant_data.get("assists", 0),
                gold_earned=participant_data.get("goldEarned", 0),
                total_damage_dealt=participant_data.get("totalDamageDealt", 0),
                total_damage_taken=participant_data.get("totalDamageTaken", 0),
                minions_killed=participant_data.get("totalMinionsKilled", 0),
                vision_score=participant_data.get("visionScore", 0),
                won=participant_data.get("win", False),
            )
            self.db.add(match_participant)

        self.db.commit()
        logger.info(f"Stored match {match.match_id} with {len(participants)} participants")

    def _get_regional_routing(self, platform_region: str) -> str:
        """Get regional routing for platform region.

        Args:
            platform_region: Platform region code (e.g., na1, euw1).

        Returns:
            Regional routing code (e.g., americas, europe).
        """
        region_map = {
            "na1": "americas",
            "br1": "americas",
            "la1": "americas",
            "la2": "americas",
            "euw1": "europe",
            "eun1": "europe",
            "tr1": "europe",
            "ru": "europe",
            "kr": "asia",
            "jp1": "asia",
        }
        return region_map.get(platform_region.lower(), "americas")

    async def collect_all_players(self) -> dict:
        """Collect matches for all tracked players.

        Returns:
            Summary of collection results.
        """
        players = self.db.query(Player).all()
        logger.info(f"Starting collection for {len(players)} players")

        total_matches = 0
        errors = 0

        for player in players:
            try:
                matches_collected = await self.collect_player_matches(player)
                total_matches += matches_collected
            except Exception as e:
                logger.error(f"Error collecting for {player.summoner_name}: {e}")
                errors += 1

        summary = {
            "players_processed": len(players),
            "total_matches_collected": total_matches,
            "errors": errors,
        }

        logger.info(f"Collection complete: {summary}")
        return summary
