"""
test_venues.py
--------------
Full test venue list: all 11 WC2026 stadiums + 9 major US venues.
Used by evaluator.py for performance benchmarking.
"""

from typing import Any

# All 11 WC2026 host stadiums
WC2026_VENUES: list[dict[str, Any]] = [
    {"id": "metlife",        "name": "MetLife Stadium",          "city": "East Rutherford", "state": "NJ"},
    {"id": "sofi",           "name": "SoFi Stadium",             "city": "Inglewood",       "state": "CA"},
    {"id": "att",            "name": "AT&T Stadium",             "city": "Arlington",        "state": "TX"},
    {"id": "levis",          "name": "Levi's Stadium",           "city": "Santa Clara",     "state": "CA"},
    {"id": "hardrock",       "name": "Hard Rock Stadium",        "city": "Miami Gardens",   "state": "FL"},
    {"id": "mercedesbenz",   "name": "Mercedes-Benz Stadium",    "city": "Atlanta",          "state": "GA"},
    {"id": "arrowhead",      "name": "Arrowhead Stadium",        "city": "Kansas City",     "state": "MO"},
    {"id": "gillette",       "name": "Gillette Stadium",         "city": "Foxborough",      "state": "MA"},
    {"id": "lincolnfinancial","name": "Lincoln Financial Field", "city": "Philadelphia",    "state": "PA"},
    {"id": "lumenfield",     "name": "Lumen Field",              "city": "Seattle",          "state": "WA"},
    {"id": "cottonbowl",     "name": "Cotton Bowl Stadium",      "city": "Dallas",           "state": "TX"},
]

# 9 additional major US venues for broader evaluation
ADDITIONAL_VENUES: list[dict[str, Any]] = [
    {
        "id": "msg",
        "name": "Madison Square Garden",
        "city": "New York",
        "state": "NY",
        "lat": 40.7505,
        "lng": -73.9934,
    },
    {
        "id": "cryptoarena",
        "name": "Crypto.com Arena",
        "city": "Los Angeles",
        "state": "CA",
        "lat": 34.0430,
        "lng": -118.2673,
    },
    {
        "id": "unitedcenter",
        "name": "United Center",
        "city": "Chicago",
        "state": "IL",
        "lat": 41.8806,
        "lng": -87.6742,
    },
    {
        "id": "chasecenter",
        "name": "Chase Center",
        "city": "San Francisco",
        "state": "CA",
        "lat": 37.7679,
        "lng": -122.3879,
    },
    {
        "id": "fenway",
        "name": "Fenway Park",
        "city": "Boston",
        "state": "MA",
        "lat": 42.3467,
        "lng": -71.0972,
    },
    {
        "id": "wrigley",
        "name": "Wrigley Field",
        "city": "Chicago",
        "state": "IL",
        "lat": 41.9484,
        "lng": -87.6553,
    },
    {
        "id": "dodger",
        "name": "Dodger Stadium",
        "city": "Los Angeles",
        "state": "CA",
        "lat": 34.0739,
        "lng": -118.2400,
    },
    {
        "id": "oracle",
        "name": "Oracle Park",
        "city": "San Francisco",
        "state": "CA",
        "lat": 37.7786,
        "lng": -122.3893,
    },
    {
        "id": "yankee",
        "name": "Yankee Stadium",
        "city": "New York",
        "state": "NY",
        "lat": 40.8296,
        "lng": -73.9262,
    },
]

# Combined list of all 20 test venues
ALL_TEST_VENUES: list[dict[str, Any]] = WC2026_VENUES + ADDITIONAL_VENUES

# The 5 venues chosen for cache performance testing (run twice each)
CACHE_TEST_VENUE_IDS: list[str] = ["metlife", "sofi", "att", "msg", "chasecenter"]
