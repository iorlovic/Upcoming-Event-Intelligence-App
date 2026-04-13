"""
llm_enricher.py
---------------
Uses Claude claude-sonnet-4-20250514 to generate:
  1. Stadium insight paragraphs for /stadium/{id}/insight
  2. One-line AI summaries for each event (batched per venue)

Returns only valid JSON — no preamble, no markdown fences.
Retries up to 3 times on failure.
Logs response time for every call.
"""

from __future__ import annotations

import json
import logging
import os
import time
from typing import Any, Optional

import anthropic
from dotenv import load_dotenv

load_dotenv()
logger = logging.getLogger(__name__)

MODEL: str = "claude-sonnet-4-20250514"
MAX_RETRIES: int = 3
client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY", ""))


# ---------------------------------------------------------------------------
# Internal helpers
# ---------------------------------------------------------------------------


def _call_claude(system: str, user: str, max_tokens: int = 1024) -> "tuple[str, int]":
    """
    Call Claude with retry logic.

    Returns (content_text, elapsed_ms).
    Raises RuntimeError after MAX_RETRIES failures.
    """
    last_error: Optional[Exception] = None
    for attempt in range(1, MAX_RETRIES + 1):
        start = time.perf_counter()
        try:
            message = client.messages.create(
                model=MODEL,
                max_tokens=max_tokens,
                system=system,
                messages=[{"role": "user", "content": user}],
            )
            elapsed = int((time.perf_counter() - start) * 1000)
            logger.info("Claude responded in %dms (attempt %d)", elapsed, attempt)
            return message.content[0].text, elapsed
        except anthropic.APIError as exc:
            last_error = exc
            elapsed = int((time.perf_counter() - start) * 1000)
            logger.warning(
                "Claude API error on attempt %d/%d after %dms: %s",
                attempt,
                MAX_RETRIES,
                elapsed,
                exc,
            )
            if attempt < MAX_RETRIES:
                time.sleep(2**attempt)  # exponential back-off: 2s, 4s
    raise RuntimeError(f"Claude API failed after {MAX_RETRIES} attempts: {last_error}")


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------


def generate_stadium_insight(
    stadium_name: str,
    city: str,
    state: str,
    capacity: int,
    wc_matches: list[dict[str, Any]],
    facts: dict[str, Any],
) -> dict[str, Any]:
    """
    Generate a 3-4 sentence stadium insight for WC2026 context.

    Returns:
        {
            "insight": str,
            "response_time_ms": int,
            "error": str | None,
        }
    """
    system = (
        "You are a knowledgeable FIFA World Cup analyst and sports journalist. "
        "Generate a rich, engaging 3-4 sentence insight about a specific stadium's role "
        "in the 2026 FIFA World Cup. Cover: its World Cup significance, notable matches "
        "being hosted, stadium history and capacity context, and what makes it unique for WC2026. "
        "Write in an authoritative yet accessible tone — like an ESPN feature. "
        "Return ONLY valid JSON with a single key 'insight' containing the paragraph string. "
        "No markdown, no preamble, no extra keys."
    )

    rounds_hosted = sorted({m["round"] for m in wc_matches})
    match_summary = ", ".join(rounds_hosted)

    user = (
        f"Stadium: {stadium_name}\n"
        f"Location: {city}, {state}\n"
        f"Capacity: {capacity:,}\n"
        f"World Cup rounds hosted: {match_summary}\n"
        f"Additional facts: {json.dumps(facts, indent=2)}\n\n"
        "Generate the stadium insight JSON."
    )

    try:
        raw, elapsed = _call_claude(system, user, max_tokens=512)
        # Strip potential accidental markdown fences
        raw = raw.strip().lstrip("```json").lstrip("```").rstrip("```").strip()
        parsed = json.loads(raw)
        return {"insight": parsed["insight"], "response_time_ms": elapsed, "error": None}
    except (RuntimeError, json.JSONDecodeError, KeyError) as exc:
        logger.error("Insight generation failed for %s: %s", stadium_name, exc)
        return {
            "insight": (
                f"{stadium_name} in {city}, {state} is a premier 2026 FIFA World Cup venue "
                f"with a capacity of {capacity:,} fans. It hosts {match_summary} matches as part "
                "of the landmark tournament being held across the United States, Canada, and Mexico."
            ),
            "response_time_ms": 0,
            "error": str(exc),
        }


def enrich_events(
    stadium_name: str,
    city: str,
    events: list[dict[str, Any]],
) -> dict[str, Any]:
    """
    Batch-enrich all events for a venue with a one-line AI summary each.

    Returns:
        {
            "enriched_events": [...],   # original events + "ai_summary" field
            "response_time_ms": int,
            "error": str | None,
        }
    """
    if not events:
        return {"enriched_events": [], "response_time_ms": 0, "error": None}

    system = (
        "You are a concise event analyst. Given a list of events at a sports venue, "
        "add a one-sentence, compelling AI summary for each event that would excite a fan. "
        "Return ONLY valid JSON: an array of objects, each with 'index' (int, 0-based) "
        "and 'ai_summary' (string). No markdown, no preamble."
    )

    event_list = [
        {"index": i, "name": e["name"], "date": e.get("date", ""), "description": e.get("description", "")}
        for i, e in enumerate(events)
    ]

    user = (
        f"Venue: {stadium_name}, {city}\n"
        f"Events: {json.dumps(event_list, indent=2)}\n\n"
        "Generate the enrichment JSON array."
    )

    try:
        raw, elapsed = _call_claude(system, user, max_tokens=1024)
        raw = raw.strip().lstrip("```json").lstrip("```").rstrip("```").strip()
        summaries: list[dict[str, Any]] = json.loads(raw)

        # Map summaries back to events by index
        summary_map: dict[int, str] = {s["index"]: s["ai_summary"] for s in summaries}
        enriched = [
            {**evt, "ai_summary": summary_map.get(i, "")}
            for i, evt in enumerate(events)
        ]
        return {"enriched_events": enriched, "response_time_ms": elapsed, "error": None}
    except (RuntimeError, json.JSONDecodeError, KeyError) as exc:
        logger.error("Event enrichment failed for %s: %s", stadium_name, exc)
        enriched = [{**evt, "ai_summary": ""} for evt in events]
        return {"enriched_events": enriched, "response_time_ms": 0, "error": str(exc)}
