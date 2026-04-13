"""
main.py
-------
FastAPI application for the Venue Intelligence App.

Endpoints:
  GET /                           → Serve the SPA
  GET /stadiums                   → All 11 WC2026 stadium summaries
  GET /stadium/{stadium_id}       → Full stadium detail + match schedule
  GET /stadium/{stadium_id}/events  → Serpapi events + LLM enrichment (cached 1h)
  GET /stadium/{stadium_id}/insight → Claude stadium insight (cached 24h)
  GET /worldcup/schedule          → Complete match schedule sorted by date
  GET /worldcup/cities            → Host-city summaries
  GET /health                     → Service health + cache stats
"""

import logging
import time
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles

from cache import EVENTS_TTL, INSIGHTS_TTL, cache, events_key, insight_key
from llm_enricher import enrich_events, generate_stadium_insight
from serpapi_client import fetch_venue_events
from world_cup_data import (
    CITY_HIGHLIGHTS,
    STADIUMS,
    WORLD_CUP_FACTS,
    get_all_stadiums_summary,
    get_full_schedule,
)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s — %(message)s",
)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Venue Intelligence App",
    description="2026 FIFA World Cup USA stadium intelligence powered by Claude AI + SerpApi",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["GET"],
    allow_headers=["*"],
)

# Serve static files (frontend)
STATIC_DIR = Path(__file__).parent / "static"
app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")


# ---------------------------------------------------------------------------
# Root — serve the SPA
# ---------------------------------------------------------------------------


@app.get("/", include_in_schema=False)
async def root() -> FileResponse:
    return FileResponse(str(STATIC_DIR / "index.html"))


# ---------------------------------------------------------------------------
# /stadiums
# ---------------------------------------------------------------------------


@app.get("/stadiums")
async def list_stadiums() -> JSONResponse:
    """Return all 11 WC2026 stadium summaries for map rendering."""
    return JSONResponse({"stadiums": get_all_stadiums_summary()})


# ---------------------------------------------------------------------------
# /stadium/{stadium_id}
# ---------------------------------------------------------------------------


@app.get("/stadium/{stadium_id}")
async def get_stadium(stadium_id: str) -> JSONResponse:
    """Return full stadium details including match schedule."""
    stadium = STADIUMS.get(stadium_id)
    if not stadium:
        raise HTTPException(status_code=404, detail=f"Stadium '{stadium_id}' not found.")
    return JSONResponse(stadium)


# ---------------------------------------------------------------------------
# /stadium/{stadium_id}/events
# ---------------------------------------------------------------------------


@app.get("/stadium/{stadium_id}/events")
async def get_stadium_events(stadium_id: str) -> JSONResponse:
    """
    Fetch upcoming real-world events at this stadium via SerpApi,
    enrich them with Claude one-line summaries, and cache for 1 hour.
    """
    stadium = STADIUMS.get(stadium_id)
    if not stadium:
        raise HTTPException(status_code=404, detail=f"Stadium '{stadium_id}' not found.")

    cache_key = events_key(stadium_id)
    cached = cache.get(cache_key)
    if cached is not None:
        logger.info("Cache HIT for events:%s", stadium_id)
        return JSONResponse({**cached, "cache_hit": True})

    logger.info("Cache MISS for events:%s — fetching from SerpApi", stadium_id)
    t0 = time.perf_counter()

    serpapi_result = fetch_venue_events(
        stadium_name=stadium["name"],
        city=stadium["city"],
        state=stadium["state"],
    )

    enrichment = enrich_events(
        stadium_name=stadium["name"],
        city=stadium["city"],
        events=serpapi_result["events"],
    )

    total_ms = int((time.perf_counter() - t0) * 1000)

    payload = {
        "stadium_id": stadium_id,
        "stadium_name": stadium["name"],
        "city": stadium["city"],
        "state": stadium["state"],
        "events": enrichment["enriched_events"],
        "event_count": len(enrichment["enriched_events"]),
        "serpapi_query": serpapi_result["query"],
        "serpapi_response_time_ms": serpapi_result["response_time_ms"],
        "llm_response_time_ms": enrichment["response_time_ms"],
        "total_response_time_ms": total_ms,
        "serpapi_error": serpapi_result.get("error"),
        "llm_error": enrichment.get("error"),
        "cache_hit": False,
    }

    cache.set(cache_key, payload, EVENTS_TTL)
    return JSONResponse(payload)


# ---------------------------------------------------------------------------
# /stadium/{stadium_id}/insight
# ---------------------------------------------------------------------------


@app.get("/stadium/{stadium_id}/insight")
async def get_stadium_insight(stadium_id: str) -> JSONResponse:
    """
    Generate a Claude-powered stadium insight paragraph.
    Cached for 24 hours.
    """
    stadium = STADIUMS.get(stadium_id)
    if not stadium:
        raise HTTPException(status_code=404, detail=f"Stadium '{stadium_id}' not found.")

    cache_key = insight_key(stadium_id)
    cached = cache.get(cache_key)
    if cached is not None:
        logger.info("Cache HIT for insight:%s", stadium_id)
        return JSONResponse({**cached, "cache_hit": True})

    logger.info("Cache MISS for insight:%s — calling Claude", stadium_id)
    facts = WORLD_CUP_FACTS.get(stadium_id, {})

    result = generate_stadium_insight(
        stadium_name=stadium["name"],
        city=stadium["city"],
        state=stadium["state"],
        capacity=stadium["capacity"],
        wc_matches=stadium["matches"],
        facts=facts,
    )

    payload = {
        "stadium_id": stadium_id,
        "stadium_name": stadium["name"],
        **result,
        "cache_hit": False,
    }

    cache.set(cache_key, payload, INSIGHTS_TTL)
    return JSONResponse(payload)


# ---------------------------------------------------------------------------
# /worldcup/schedule
# ---------------------------------------------------------------------------


@app.get("/worldcup/schedule")
async def get_worldcup_schedule() -> JSONResponse:
    """Return the complete 2026 FIFA World Cup match schedule sorted by date."""
    schedule = get_full_schedule()
    return JSONResponse({"match_count": len(schedule), "schedule": schedule})


# ---------------------------------------------------------------------------
# /worldcup/cities
# ---------------------------------------------------------------------------


@app.get("/worldcup/cities")
async def get_worldcup_cities() -> JSONResponse:
    """Return a summary of each WC2026 host city."""
    cities = []
    for stadium in STADIUMS.values():
        city_data = CITY_HIGHLIGHTS.get(stadium["city"], {})
        cities.append(
            {
                "stadium_id": stadium["id"],
                "stadium_name": stadium["name"],
                "city": stadium["city"],
                "state": stadium["state"],
                "match_count": len(stadium["matches"]),
                "capacity": stadium["capacity"],
                "is_final_venue": stadium["is_final_venue"],
                "is_semifinal_venue": stadium["is_semifinal_venue"],
                **city_data,
            }
        )
    return JSONResponse({"city_count": len(cities), "cities": cities})


# ---------------------------------------------------------------------------
# /health
# ---------------------------------------------------------------------------


@app.get("/health")
async def health() -> JSONResponse:
    """Return service health status and cache statistics."""
    return JSONResponse(
        {
            "status": "ok",
            "service": "Venue Intelligence App",
            "version": "1.0.0",
            "stadium_count": len(STADIUMS),
            "cache": cache.stats,
        }
    )
