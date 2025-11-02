"""Riot API client."""
import asyncio
import logging
from typing import Any
import httpx

from ..core.config import settings

logger = logging.getLogger(__name__)


class RiotAPIClient:
    """Client for interacting with Riot Games API."""

    # API endpoints by region
    REGIONAL_ENDPOINTS = {
        "americas": "https://americas.api.riotgames.com",
        "asia": "https://asia.api.riotgames.com",
        "europe": "https://europe.api.riotgames.com",
        "sea": "https://sea.api.riotgames.com",
    }

    PLATFORM_ENDPOINTS = {
        "na1": "https://na1.api.riotgames.com",
        "euw1": "https://euw1.api.riotgames.com",
        "eun1": "https://eun1.api.riotgames.com",
        "kr": "https://kr.api.riotgames.com",
        "br1": "https://br1.api.riotgames.com",
    }

    def __init__(self, api_key: str | None = None):
        """Initialize Riot API client.

        Args:
            api_key: Riot API key. If not provided, uses settings.
        """
        self.api_key = api_key or settings.riot_api_key
        if not self.api_key:
            raise ValueError("Riot API key is required")

        self.headers = {
            "X-Riot-Token": self.api_key,
            "Accept": "application/json",
        }

    async def _make_request(self, url: str, params: dict | None = None) -> dict[str, Any]:
        """Make HTTP request to Riot API.

        Args:
            url: Full URL to request.
            params: Query parameters.

        Returns:
            JSON response data.

        Raises:
            httpx.HTTPError: If request fails.
        """
        async with httpx.AsyncClient() as client:
            try:
                response = await client.get(url, headers=self.headers, params=params, timeout=10.0)
                response.raise_for_status()
                return response.json()
            except httpx.HTTPStatusError as e:
                logger.error(f"HTTP error {e.response.status_code}: {e.response.text}")
                raise
            except httpx.RequestError as e:
                logger.error(f"Request error: {e}")
                raise

    async def get_summoner_by_name(self, summoner_name: str, region: str = "na1") -> dict:
        """Get summoner by name.

        Args:
            summoner_name: Summoner name.
            region: Region (platform) code.

        Returns:
            Summoner data.
        """
        base_url = self.PLATFORM_ENDPOINTS.get(region.lower())
        if not base_url:
            raise ValueError(f"Invalid region: {region}")

        url = f"{base_url}/lol/summoner/v4/summoners/by-name/{summoner_name}"
        return await self._make_request(url)

    async def get_summoner_by_puuid(self, puuid: str, region: str = "na1") -> dict:
        """Get summoner by PUUID.

        Args:
            puuid: Player UUID.
            region: Region (platform) code.

        Returns:
            Summoner data.
        """
        base_url = self.PLATFORM_ENDPOINTS.get(region.lower())
        if not base_url:
            raise ValueError(f"Invalid region: {region}")

        url = f"{base_url}/lol/summoner/v4/summoners/by-puuid/{puuid}"
        return await self._make_request(url)

    async def get_match_ids_by_puuid(
        self,
        puuid: str,
        region: str = "americas",
        start: int = 0,
        count: int = 20,
    ) -> list[str]:
        """Get match IDs for a player.

        Args:
            puuid: Player UUID.
            region: Regional routing (americas, europe, asia, sea).
            start: Start index.
            count: Number of matches to retrieve.

        Returns:
            List of match IDs.
        """
        base_url = self.REGIONAL_ENDPOINTS.get(region.lower())
        if not base_url:
            raise ValueError(f"Invalid region: {region}")

        url = f"{base_url}/lol/match/v5/matches/by-puuid/{puuid}/ids"
        params = {"start": start, "count": count}
        return await self._make_request(url, params)

    async def get_match(self, match_id: str, region: str = "americas") -> dict:
        """Get match details.

        Args:
            match_id: Match ID.
            region: Regional routing (americas, europe, asia, sea).

        Returns:
            Match data.
        """
        base_url = self.REGIONAL_ENDPOINTS.get(region.lower())
        if not base_url:
            raise ValueError(f"Invalid region: {region}")

        url = f"{base_url}/lol/match/v5/matches/{match_id}"
        return await self._make_request(url)

    async def get_champion_mastery(
        self,
        puuid: str,
        region: str = "na1",
    ) -> list[dict]:
        """Get champion mastery for a player.

        Args:
            puuid: Player UUID.
            region: Region (platform) code.

        Returns:
            List of champion mastery data.
        """
        base_url = self.PLATFORM_ENDPOINTS.get(region.lower())
        if not base_url:
            raise ValueError(f"Invalid region: {region}")

        url = f"{base_url}/lol/champion-mastery/v4/champion-masteries/by-puuid/{puuid}"
        return await self._make_request(url)


# Example usage
async def main():
    """Example usage of Riot API client."""
    client = RiotAPIClient()

    # Get summoner
    summoner = await client.get_summoner_by_name("HideOnBush", "kr")
    print(f"Summoner: {summoner}")

    # Get matches
    matches = await client.get_match_ids_by_puuid(summoner["puuid"], "asia", count=5)
    print(f"Matches: {matches}")


if __name__ == "__main__":
    asyncio.run(main())
