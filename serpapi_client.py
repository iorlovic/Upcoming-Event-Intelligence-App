"""
serpapi_client.py
-----------------
Fetches real upcoming events at a venue using the SerpApi Google Events engine.
Logs response time for every API call.
"""

from __future__ import annotations

import logging
import os
import time
from typing import Any, Optional

import httpx
from dotenv import load_dotenv

load_dotenv()
logger = logging.getLogger(__name__)

SERPAPI_KEY: str = os.getenv("SERPAPI_KEY", "")
SERPAPI_BASE_URL: str = "https://serpapi.com/search.json"
REQUEST_TIMEOUT: int = 15  # seconds


def _categorize_event(name: str, description: str) -> str:
    """Classify an event as Sports, Music, or Other based on keywords."""
    text = (name + " " + description).lower()
    sports_terms = {
        "nfl", "nba", "mlb", "nhl", "mls", "soccer", "football", "basketball",
        "baseball", "hockey", "game", "match", "playoff", "championship",
        "super bowl", "stadium", "arena",
    }
    music_terms = {
        "concert", "tour", "festival", "live music", "show", "performance",
        "artist", "band", "singer",
    }
    if any(term in text for term in sports_terms):
        return "Sports"
    if any(term in text for term in music_terms):
        return "Music"
    return "Other"


def fetch_venue_events(
    stadium_name: str,
    city: str,
    state: str,
    max_results: int = 10,
) -> dict[str, Any]:
    """
    Query SerpApi for upcoming events at a venue.

    Returns a dict:
        {
            "events": [...],
            "response_time_ms": int,
            "query": str,
            "error": str | None,
        }
    """
    if not SERPAPI_KEY:
        logger.warning("SERPAPI_KEY not configured — returning empty events list.")
        return {
            "events": [],
            "response_time_ms": 0,
            "query": "",
            "error": "SERPAPI_KEY not set",
        }

    query = f"events at {stadium_name} {city} {state} 2026"
    params: dict[str, Any] = {
        "engine": "google_events",
        "q": query,
        "api_key": SERPAPI_KEY,
        "num": max_results,
        "hl": "en",
        "gl": "us",
    }

    start = time.perf_counter()
    try:
        with httpx.Client(timeout=REQUEST_TIMEOUT) as client:
            resp = client.get(SERPAPI_BASE_URL, params=params)
            resp.raise_for_status()
            data = resp.json()
    except httpx.TimeoutException:
        elapsed = int((time.perf_counter() - start) * 1000)
        logger.error("SerpApi request timed out after %dms for %s", elapsed, stadium_name)
        return {"events": [], "response_time_ms": elapsed, "query": query, "error": "timeout"}
    except httpx.HTTPStatusError as exc:
        elapsed = int((time.perf_counter() - start) * 1000)
        logger.error("SerpApi HTTP error %s for %s", exc.response.status_code, stadium_name)
        return {
            "events": [],
            "response_time_ms": elapsed,
            "query": query,
            "error": f"HTTP {exc.response.status_code}",
        }
    except Exception as exc:  # noqa: BLE001
        elapsed = int((time.perf_counter() - start) * 1000)
        logger.error("SerpApi unexpected error for %s: %s", stadium_name, exc)
        return {"events": [], "response_time_ms": elapsed, "query": query, "error": str(exc)}

    elapsed = int((time.perf_counter() - start) * 1000)
    logger.info("SerpApi responded in %dms for %s", elapsed, stadium_name)

    raw_events: list[dict[str, Any]] = data.get("events_results", [])
    parsed: list[dict[str, Any]] = []

    for evt in raw_events[:max_results]:
        name: str = evt.get("title", "Unnamed Event")
        description: str = evt.get("description", "")
        date_info: dict = evt.get("date", {})
        venue_info: dict = evt.get("venue", {})
        ticket_info: list = evt.get("ticket_info", [])

        # Extract ticket URL — prefer cheapest option
        ticket_url: Optional[str] = None
        ticket_price: Optional[str] = None
        for ti in ticket_info:
            if ti.get("link"):
                ticket_url = ti["link"]
                ticket_price = ti.get("price")
                break

        parsed.append(
            {
                "name": name,
                "date": date_info.get("start_date", ""),
                "time": date_info.get("when", ""),
                "description": description,
                "venue_name": venue_info.get("name", stadium_name),
                "category": _categorize_event(name, description),
                "ticket_url": ticket_url,
                "ticket_price": ticket_price,
                "thumbnail": evt.get("thumbnail", None),
            }
        )

    return {
        "events": parsed,
        "response_time_ms": elapsed,
        "query": query,
        "error": None,
    }
