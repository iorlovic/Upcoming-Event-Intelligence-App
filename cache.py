"""
cache.py
--------
In-memory TTL cache with hit/miss tracking for stadium events and insights.
"""

from __future__ import annotations

import time
from typing import Any, Optional


class TTLCache:
    """Thread-safe-ish in-memory cache with per-entry TTL support."""

    def __init__(self) -> None:
        self._store: dict[str, dict[str, Any]] = {}
        self._stats = {"hits": 0, "misses": 0}

    # ------------------------------------------------------------------
    # Core operations
    # ------------------------------------------------------------------

    def get(self, key: str) -> Optional[Any]:
        """Return cached value if present and not expired, else None."""
        entry = self._store.get(key)
        if entry is None:
            self._stats["misses"] += 1
            return None
        if time.time() > entry["expires_at"]:
            del self._store[key]
            self._stats["misses"] += 1
            return None
        self._stats["hits"] += 1
        return entry["value"]

    def set(self, key: str, value: Any, ttl_seconds: int) -> None:
        """Store a value with a TTL in seconds."""
        self._store[key] = {
            "value": value,
            "expires_at": time.time() + ttl_seconds,
            "created_at": time.time(),
        }

    def delete(self, key: str) -> None:
        """Remove a key from the cache."""
        self._store.pop(key, None)

    def clear(self) -> None:
        """Evict all entries."""
        self._store.clear()

    # ------------------------------------------------------------------
    # Stats
    # ------------------------------------------------------------------

    @property
    def stats(self) -> dict[str, Any]:
        total = self._stats["hits"] + self._stats["misses"]
        hit_rate = (self._stats["hits"] / total * 100) if total > 0 else 0.0
        return {
            "hits": self._stats["hits"],
            "misses": self._stats["misses"],
            "total_requests": total,
            "hit_rate_pct": round(hit_rate, 1),
            "cached_keys": len(self._store),
        }

    def reset_stats(self) -> None:
        self._stats = {"hits": 0, "misses": 0}


# ---------------------------------------------------------------------------
# TTL constants
# ---------------------------------------------------------------------------

EVENTS_TTL: int = 60 * 60        # 1 hour
INSIGHTS_TTL: int = 24 * 60 * 60  # 24 hours

# ---------------------------------------------------------------------------
# Cache key helpers
# ---------------------------------------------------------------------------


def events_key(stadium_id: str) -> str:
    return f"events:{stadium_id}"


def insight_key(stadium_id: str) -> str:
    return f"insight:{stadium_id}"


# Singleton instance shared across the app
cache = TTLCache()
