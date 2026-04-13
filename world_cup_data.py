"""
world_cup_data.py
-----------------
All hardcoded 2026 FIFA World Cup USA stadium data,
match schedules, and venue facts for LLM enrichment.
"""

from typing import Any

# ---------------------------------------------------------------------------
# Stadium registry
# ---------------------------------------------------------------------------

STADIUMS: dict[str, dict[str, Any]] = {
    "metlife": {
        "id": "metlife",
        "name": "MetLife Stadium",
        "city": "East Rutherford",
        "state": "NJ",
        "lat": 40.8135,
        "lng": -74.0745,
        "capacity": 82500,
        "description": (
            "MetLife Stadium is the crown jewel of the 2026 FIFA World Cup, "
            "hosting the tournament Final. Located in the New York metro area — "
            "the world's media capital — this state-of-the-art open-air stadium "
            "seats over 82,000 fans and regularly hosts the Super Bowl and major "
            "international events."
        ),
        "surface": "Natural Grass (for WC2026)",
        "opened": 2010,
        "is_final_venue": True,
        "is_semifinal_venue": False,
        "matches": [
            {
                "match_id": "WC2026-001",
                "round": "Opening Match",
                "date": "2026-06-11",
                "team1": "USA",
                "team2": "Group A Opponent",
                "kickoff_time": "20:00",
                "match_description": "2026 FIFA World Cup Opening Match — USA kicks off the tournament on home soil.",
            },
            {
                "match_id": "WC2026-002",
                "round": "Group Stage",
                "date": "2026-06-15",
                "team1": "Group A — Team 3",
                "team2": "Group A — Team 4",
                "kickoff_time": "15:00",
                "match_description": "Group A clash at MetLife Stadium.",
            },
            {
                "match_id": "WC2026-003",
                "round": "Group Stage",
                "date": "2026-06-19",
                "team1": "Group B — Team 1",
                "team2": "Group B — Team 2",
                "kickoff_time": "18:00",
                "match_description": "Group B encounter at MetLife Stadium.",
            },
            {
                "match_id": "WC2026-004",
                "round": "Group Stage",
                "date": "2026-06-23",
                "team1": "Group C — Team 3",
                "team2": "Group C — Team 4",
                "kickoff_time": "21:00",
                "match_description": "Group C matchday 3 at MetLife Stadium.",
            },
            {
                "match_id": "WC2026-005",
                "round": "Group Stage",
                "date": "2026-06-27",
                "team1": "Group D — Team 1",
                "team2": "Group D — Team 4",
                "kickoff_time": "15:00",
                "match_description": "Group D final matchday at MetLife Stadium.",
            },
            {
                "match_id": "WC2026-006",
                "round": "Round of 32",
                "date": "2026-07-02",
                "team1": "TBD",
                "team2": "TBD",
                "kickoff_time": "18:00",
                "match_description": "Round of 32 knockout match at MetLife Stadium.",
            },
            {
                "match_id": "WC2026-007",
                "round": "Quarterfinal",
                "date": "2026-07-10",
                "team1": "TBD",
                "team2": "TBD",
                "kickoff_time": "21:00",
                "match_description": "Quarterfinal at MetLife Stadium — one step from the Final.",
            },
            {
                "match_id": "WC2026-008",
                "round": "Final",
                "date": "2026-07-19",
                "team1": "TBD",
                "team2": "TBD",
                "kickoff_time": "18:00",
                "match_description": "2026 FIFA World Cup Final — the world watches from New York.",
            },
        ],
    },
    "sofi": {
        "id": "sofi",
        "name": "SoFi Stadium",
        "city": "Inglewood",
        "state": "CA",
        "lat": 33.9535,
        "lng": -118.3392,
        "capacity": 70240,
        "description": (
            "SoFi Stadium is one of the newest and most technologically advanced "
            "stadiums in the world, opened in 2020. Home of the LA Rams and Chargers, "
            "it features a translucent roof, a massive dual-sided video board, and is "
            "a key venue for WC2026 hosting a Semifinal."
        ),
        "surface": "Natural Grass (for WC2026)",
        "opened": 2020,
        "is_final_venue": False,
        "is_semifinal_venue": True,
        "matches": [
            {
                "match_id": "WC2026-020",
                "round": "Group Stage",
                "date": "2026-06-12",
                "team1": "Group E — Team 1",
                "team2": "Group E — Team 2",
                "kickoff_time": "15:00",
                "match_description": "Group E opener at SoFi Stadium.",
            },
            {
                "match_id": "WC2026-021",
                "round": "Group Stage",
                "date": "2026-06-16",
                "team1": "Group F — Team 3",
                "team2": "Group F — Team 4",
                "kickoff_time": "18:00",
                "match_description": "Group F encounter at SoFi Stadium.",
            },
            {
                "match_id": "WC2026-022",
                "round": "Group Stage",
                "date": "2026-06-21",
                "team1": "Group G — Team 1",
                "team2": "Group G — Team 3",
                "kickoff_time": "21:00",
                "match_description": "Group G at SoFi Stadium.",
            },
            {
                "match_id": "WC2026-023",
                "round": "Group Stage",
                "date": "2026-06-25",
                "team1": "Group H — Team 2",
                "team2": "Group H — Team 4",
                "kickoff_time": "15:00",
                "match_description": "Group H at SoFi Stadium.",
            },
            {
                "match_id": "WC2026-024",
                "round": "Round of 32",
                "date": "2026-07-03",
                "team1": "TBD",
                "team2": "TBD",
                "kickoff_time": "18:00",
                "match_description": "Round of 32 at SoFi Stadium.",
            },
            {
                "match_id": "WC2026-025",
                "round": "Semifinal",
                "date": "2026-07-15",
                "team1": "TBD",
                "team2": "TBD",
                "kickoff_time": "21:00",
                "match_description": "Semifinal at SoFi Stadium — Los Angeles on the world stage.",
            },
        ],
    },
    "att": {
        "id": "att",
        "name": "AT&T Stadium",
        "city": "Arlington",
        "state": "TX",
        "lat": 32.7473,
        "lng": -97.0945,
        "capacity": 80000,
        "description": (
            "AT&T Stadium — 'Jerry World' — is one of the largest domed stadiums "
            "in the world. Home of the Dallas Cowboys, it features the world's largest "
            "column-free interior and a massive retractable roof, making it a marquee "
            "WC2026 venue hosting a Quarterfinal."
        ),
        "surface": "FieldTurf (converted to natural grass for WC2026)",
        "opened": 2009,
        "is_final_venue": False,
        "is_semifinal_venue": False,
        "matches": [
            {
                "match_id": "WC2026-030",
                "round": "Group Stage",
                "date": "2026-06-13",
                "team1": "Group I — Team 1",
                "team2": "Group I — Team 2",
                "kickoff_time": "15:00",
                "match_description": "Group I opener at AT&T Stadium.",
            },
            {
                "match_id": "WC2026-031",
                "round": "Group Stage",
                "date": "2026-06-17",
                "team1": "Group J — Team 3",
                "team2": "Group J — Team 4",
                "kickoff_time": "18:00",
                "match_description": "Group J at AT&T Stadium.",
            },
            {
                "match_id": "WC2026-032",
                "round": "Group Stage",
                "date": "2026-06-22",
                "team1": "Group K — Team 1",
                "team2": "Group K — Team 2",
                "kickoff_time": "21:00",
                "match_description": "Group K at AT&T Stadium.",
            },
            {
                "match_id": "WC2026-033",
                "round": "Group Stage",
                "date": "2026-06-26",
                "team1": "Group L — Team 3",
                "team2": "Group L — Team 4",
                "kickoff_time": "15:00",
                "match_description": "Group L at AT&T Stadium.",
            },
            {
                "match_id": "WC2026-034",
                "round": "Round of 32",
                "date": "2026-07-04",
                "team1": "TBD",
                "team2": "TBD",
                "kickoff_time": "18:00",
                "match_description": "Round of 32 at AT&T Stadium.",
            },
            {
                "match_id": "WC2026-035",
                "round": "Quarterfinal",
                "date": "2026-07-11",
                "team1": "TBD",
                "team2": "TBD",
                "kickoff_time": "21:00",
                "match_description": "Quarterfinal at AT&T Stadium — deep in the heart of Texas.",
            },
        ],
    },
    "levis": {
        "id": "levis",
        "name": "Levi's Stadium",
        "city": "Santa Clara",
        "state": "CA",
        "lat": 37.4033,
        "lng": -121.9694,
        "capacity": 68500,
        "description": (
            "Levi's Stadium, home of the San Francisco 49ers, sits in the heart "
            "of Silicon Valley. It hosted Super Bowl 50 and is renowned for its "
            "sustainability initiatives and tech-forward features, bringing Bay Area "
            "innovation to WC2026."
        ),
        "surface": "Natural Grass",
        "opened": 2014,
        "is_final_venue": False,
        "is_semifinal_venue": False,
        "matches": [
            {
                "match_id": "WC2026-040",
                "round": "Group Stage",
                "date": "2026-06-14",
                "team1": "Group A — Team 2",
                "team2": "Group A — Team 3",
                "kickoff_time": "15:00",
                "match_description": "Group A at Levi's Stadium.",
            },
            {
                "match_id": "WC2026-041",
                "round": "Group Stage",
                "date": "2026-06-18",
                "team1": "Group B — Team 3",
                "team2": "Group B — Team 4",
                "kickoff_time": "18:00",
                "match_description": "Group B at Levi's Stadium.",
            },
            {
                "match_id": "WC2026-042",
                "round": "Group Stage",
                "date": "2026-06-24",
                "team1": "Group C — Team 1",
                "team2": "Group C — Team 2",
                "kickoff_time": "21:00",
                "match_description": "Group C at Levi's Stadium.",
            },
            {
                "match_id": "WC2026-043",
                "round": "Group Stage",
                "date": "2026-06-28",
                "team1": "Group D — Team 2",
                "team2": "Group D — Team 3",
                "kickoff_time": "15:00",
                "match_description": "Group D at Levi's Stadium.",
            },
            {
                "match_id": "WC2026-044",
                "round": "Round of 32",
                "date": "2026-07-05",
                "team1": "TBD",
                "team2": "TBD",
                "kickoff_time": "18:00",
                "match_description": "Round of 32 at Levi's Stadium.",
            },
        ],
    },
    "hardrock": {
        "id": "hardrock",
        "name": "Hard Rock Stadium",
        "city": "Miami Gardens",
        "state": "FL",
        "lat": 25.9580,
        "lng": -80.2389,
        "capacity": 65326,
        "description": (
            "Hard Rock Stadium is South Florida's premier sports venue, home of the "
            "Miami Dolphins and host of multiple Super Bowls. Its open-air design "
            "with a canopy roof creates an electric atmosphere under the Florida sun, "
            "and it hosts a WC2026 Semifinal."
        ),
        "surface": "Natural Grass",
        "opened": 1987,
        "is_final_venue": False,
        "is_semifinal_venue": True,
        "matches": [
            {
                "match_id": "WC2026-050",
                "round": "Group Stage",
                "date": "2026-06-13",
                "team1": "Group E — Team 3",
                "team2": "Group E — Team 4",
                "kickoff_time": "18:00",
                "match_description": "Group E at Hard Rock Stadium.",
            },
            {
                "match_id": "WC2026-051",
                "round": "Group Stage",
                "date": "2026-06-17",
                "team1": "Group F — Team 1",
                "team2": "Group F — Team 2",
                "kickoff_time": "21:00",
                "match_description": "Group F at Hard Rock Stadium.",
            },
            {
                "match_id": "WC2026-052",
                "round": "Group Stage",
                "date": "2026-06-22",
                "team1": "Group G — Team 2",
                "team2": "Group G — Team 4",
                "kickoff_time": "15:00",
                "match_description": "Group G at Hard Rock Stadium.",
            },
            {
                "match_id": "WC2026-053",
                "round": "Group Stage",
                "date": "2026-06-26",
                "team1": "Group H — Team 1",
                "team2": "Group H — Team 3",
                "kickoff_time": "18:00",
                "match_description": "Group H at Hard Rock Stadium.",
            },
            {
                "match_id": "WC2026-054",
                "round": "Round of 32",
                "date": "2026-07-03",
                "team1": "TBD",
                "team2": "TBD",
                "kickoff_time": "21:00",
                "match_description": "Round of 32 at Hard Rock Stadium.",
            },
            {
                "match_id": "WC2026-055",
                "round": "Semifinal",
                "date": "2026-07-16",
                "team1": "TBD",
                "team2": "TBD",
                "kickoff_time": "21:00",
                "match_description": "Semifinal at Hard Rock Stadium — Miami in the global spotlight.",
            },
        ],
    },
    "mercedesbenz": {
        "id": "mercedesbenz",
        "name": "Mercedes-Benz Stadium",
        "city": "Atlanta",
        "state": "GA",
        "lat": 33.7554,
        "lng": -84.4010,
        "capacity": 71000,
        "description": (
            "Mercedes-Benz Stadium is one of the most acclaimed sports venues in "
            "North America, featuring an innovative retractable petal roof and an "
            "immersive halo video board. Home of Atlanta United FC and the Atlanta "
            "Falcons, it brings top-tier soccer pedigree to WC2026."
        ),
        "surface": "Natural Grass",
        "opened": 2017,
        "is_final_venue": False,
        "is_semifinal_venue": False,
        "matches": [
            {
                "match_id": "WC2026-060",
                "round": "Group Stage",
                "date": "2026-06-14",
                "team1": "Group I — Team 3",
                "team2": "Group I — Team 4",
                "kickoff_time": "15:00",
                "match_description": "Group I at Mercedes-Benz Stadium.",
            },
            {
                "match_id": "WC2026-061",
                "round": "Group Stage",
                "date": "2026-06-18",
                "team1": "Group J — Team 1",
                "team2": "Group J — Team 2",
                "kickoff_time": "18:00",
                "match_description": "Group J at Mercedes-Benz Stadium.",
            },
            {
                "match_id": "WC2026-062",
                "round": "Group Stage",
                "date": "2026-06-23",
                "team1": "Group K — Team 3",
                "team2": "Group K — Team 4",
                "kickoff_time": "21:00",
                "match_description": "Group K at Mercedes-Benz Stadium.",
            },
            {
                "match_id": "WC2026-063",
                "round": "Group Stage",
                "date": "2026-06-27",
                "team1": "Group L — Team 1",
                "team2": "Group L — Team 2",
                "kickoff_time": "15:00",
                "match_description": "Group L at Mercedes-Benz Stadium.",
            },
            {
                "match_id": "WC2026-064",
                "round": "Round of 32",
                "date": "2026-07-06",
                "team1": "TBD",
                "team2": "TBD",
                "kickoff_time": "18:00",
                "match_description": "Round of 32 at Mercedes-Benz Stadium.",
            },
        ],
    },
    "arrowhead": {
        "id": "arrowhead",
        "name": "Arrowhead Stadium",
        "city": "Kansas City",
        "state": "MO",
        "lat": 39.0489,
        "lng": -94.4839,
        "capacity": 76416,
        "description": (
            "Arrowhead Stadium is renowned for having some of the loudest fans in "
            "professional football. Home of the Kansas City Chiefs, it boasts a "
            "passionate sports culture and sits in the geographic heart of America, "
            "making it a natural WC2026 host."
        ),
        "surface": "Natural Grass (for WC2026)",
        "opened": 1972,
        "is_final_venue": False,
        "is_semifinal_venue": False,
        "matches": [
            {
                "match_id": "WC2026-070",
                "round": "Group Stage",
                "date": "2026-06-15",
                "team1": "Group A — Team 1",
                "team2": "Group A — Team 4",
                "kickoff_time": "21:00",
                "match_description": "Group A at Arrowhead Stadium.",
            },
            {
                "match_id": "WC2026-071",
                "round": "Group Stage",
                "date": "2026-06-19",
                "team1": "Group B — Team 3",
                "team2": "Group B — Team 4",  # fix: was reusing team2
                "kickoff_time": "15:00",
                "match_description": "Group B at Arrowhead Stadium.",
            },
            {
                "match_id": "WC2026-072",
                "round": "Group Stage",
                "date": "2026-06-24",
                "team1": "Group C — Team 3",
                "team2": "Group C — Team 4",
                "kickoff_time": "18:00",
                "match_description": "Group C at Arrowhead Stadium.",
            },
            {
                "match_id": "WC2026-073",
                "round": "Group Stage",
                "date": "2026-06-28",
                "team1": "Group D — Team 1",
                "team2": "Group D — Team 2",
                "kickoff_time": "21:00",
                "match_description": "Group D at Arrowhead Stadium.",
            },
            {
                "match_id": "WC2026-074",
                "round": "Round of 32",
                "date": "2026-07-07",
                "team1": "TBD",
                "team2": "TBD",
                "kickoff_time": "15:00",
                "match_description": "Round of 32 at Arrowhead Stadium.",
            },
        ],
    },
    "gillette": {
        "id": "gillette",
        "name": "Gillette Stadium",
        "city": "Foxborough",
        "state": "MA",
        "lat": 42.0909,
        "lng": -71.2643,
        "capacity": 65878,
        "description": (
            "Gillette Stadium is home to the New England Patriots and New England "
            "Revolution MLS club. Located 30 miles south of Boston, it has a long "
            "history with international soccer and brings the passionate New England "
            "sports culture to WC2026."
        ),
        "surface": "FieldTurf (converted to natural grass for WC2026)",
        "opened": 2002,
        "is_final_venue": False,
        "is_semifinal_venue": False,
        "matches": [
            {
                "match_id": "WC2026-080",
                "round": "Group Stage",
                "date": "2026-06-16",
                "team1": "Group E — Team 1",
                "team2": "Group E — Team 3",
                "kickoff_time": "18:00",
                "match_description": "Group E at Gillette Stadium.",
            },
            {
                "match_id": "WC2026-081",
                "round": "Group Stage",
                "date": "2026-06-20",
                "team1": "Group F — Team 2",
                "team2": "Group F — Team 4",
                "kickoff_time": "21:00",
                "match_description": "Group F at Gillette Stadium.",
            },
            {
                "match_id": "WC2026-082",
                "round": "Group Stage",
                "date": "2026-06-25",
                "team1": "Group G — Team 1",
                "team2": "Group G — Team 2",
                "kickoff_time": "15:00",
                "match_description": "Group G at Gillette Stadium.",
            },
            {
                "match_id": "WC2026-083",
                "round": "Group Stage",
                "date": "2026-06-29",
                "team1": "Group H — Team 3",
                "team2": "Group H — Team 4",
                "kickoff_time": "18:00",
                "match_description": "Group H at Gillette Stadium.",
            },
            {
                "match_id": "WC2026-084",
                "round": "Round of 32",
                "date": "2026-07-07",
                "team1": "TBD",
                "team2": "TBD",
                "kickoff_time": "21:00",
                "match_description": "Round of 32 at Gillette Stadium.",
            },
        ],
    },
    "lincolnfinancial": {
        "id": "lincolnfinancial",
        "name": "Lincoln Financial Field",
        "city": "Philadelphia",
        "state": "PA",
        "lat": 39.9008,
        "lng": -75.1674,
        "capacity": 69796,
        "description": (
            "Lincoln Financial Field is home to the Philadelphia Eagles and has "
            "a storied history with international soccer. Philadelphia's rich "
            "sporting culture and passionate fanbase make it a natural fit for "
            "WC2026 group-stage action."
        ),
        "surface": "Natural Grass",
        "opened": 2003,
        "is_final_venue": False,
        "is_semifinal_venue": False,
        "matches": [
            {
                "match_id": "WC2026-090",
                "round": "Group Stage",
                "date": "2026-06-12",
                "team1": "Group I — Team 1",
                "team2": "Group I — Team 3",
                "kickoff_time": "15:00",
                "match_description": "Group I at Lincoln Financial Field.",
            },
            {
                "match_id": "WC2026-091",
                "round": "Group Stage",
                "date": "2026-06-16",
                "team1": "Group J — Team 2",
                "team2": "Group J — Team 4",
                "kickoff_time": "18:00",
                "match_description": "Group J at Lincoln Financial Field.",
            },
            {
                "match_id": "WC2026-092",
                "round": "Group Stage",
                "date": "2026-06-21",
                "team1": "Group K — Team 1",
                "team2": "Group K — Team 3",
                "kickoff_time": "21:00",
                "match_description": "Group K at Lincoln Financial Field.",
            },
            {
                "match_id": "WC2026-093",
                "round": "Group Stage",
                "date": "2026-06-25",
                "team1": "Group L — Team 2",
                "team2": "Group L — Team 4",
                "kickoff_time": "15:00",
                "match_description": "Group L at Lincoln Financial Field.",
            },
            {
                "match_id": "WC2026-094",
                "round": "Round of 32",
                "date": "2026-07-08",
                "team1": "TBD",
                "team2": "TBD",
                "kickoff_time": "18:00",
                "match_description": "Round of 32 at Lincoln Financial Field.",
            },
        ],
    },
    "lumenfield": {
        "id": "lumenfield",
        "name": "Lumen Field",
        "city": "Seattle",
        "state": "WA",
        "lat": 47.5952,
        "lng": -122.3316,
        "capacity": 69000,
        "description": (
            "Lumen Field is home to the Seattle Seahawks and Seattle Sounders FC — "
            "one of MLS's most successful clubs. Its passionate, soccer-savvy fanbase "
            "and stunning Pacific Northwest backdrop make it a premier WC2026 venue."
        ),
        "surface": "FieldTurf (converted to natural grass for WC2026)",
        "opened": 2002,
        "is_final_venue": False,
        "is_semifinal_venue": False,
        "matches": [
            {
                "match_id": "WC2026-100",
                "round": "Group Stage",
                "date": "2026-06-14",
                "team1": "Group E — Team 2",
                "team2": "Group E — Team 4",
                "kickoff_time": "15:00",
                "match_description": "Group E at Lumen Field.",
            },
            {
                "match_id": "WC2026-101",
                "round": "Group Stage",
                "date": "2026-06-18",
                "team1": "Group F — Team 1",
                "team2": "Group F — Team 3",
                "kickoff_time": "18:00",
                "match_description": "Group F at Lumen Field.",
            },
            {
                "match_id": "WC2026-102",
                "round": "Group Stage",
                "date": "2026-06-23",
                "team1": "Group G — Team 2",
                "team2": "Group G — Team 3",
                "kickoff_time": "21:00",
                "match_description": "Group G at Lumen Field.",
            },
            {
                "match_id": "WC2026-103",
                "round": "Group Stage",
                "date": "2026-06-27",
                "team1": "Group H — Team 1",
                "team2": "Group H — Team 2",
                "kickoff_time": "15:00",
                "match_description": "Group H at Lumen Field.",
            },
            {
                "match_id": "WC2026-104",
                "round": "Round of 32",
                "date": "2026-07-09",
                "team1": "TBD",
                "team2": "TBD",
                "kickoff_time": "18:00",
                "match_description": "Round of 32 at Lumen Field.",
            },
        ],
    },
    "cottonbowl": {
        "id": "cottonbowl",
        "name": "Cotton Bowl Stadium",
        "city": "Dallas",
        "state": "TX",
        "lat": 32.8371,
        "lng": -96.7470,
        "capacity": 92100,
        "description": (
            "Cotton Bowl Stadium is a historic icon in Dallas's Fair Park, one of "
            "the largest stadiums in the USA with over 92,000 capacity. Originally "
            "built in 1930 and renovated for WC2026, it brings vintage Americana "
            "grandeur to the world's greatest tournament."
        ),
        "surface": "Natural Grass",
        "opened": 1930,
        "is_final_venue": False,
        "is_semifinal_venue": False,
        "matches": [
            {
                "match_id": "WC2026-110",
                "round": "Group Stage",
                "date": "2026-06-15",
                "team1": "Group I — Team 2",
                "team2": "Group I — Team 4",
                "kickoff_time": "21:00",
                "match_description": "Group I at Cotton Bowl Stadium.",
            },
            {
                "match_id": "WC2026-111",
                "round": "Group Stage",
                "date": "2026-06-19",
                "team1": "Group J — Team 1",
                "team2": "Group J — Team 3",
                "kickoff_time": "15:00",
                "match_description": "Group J at Cotton Bowl Stadium.",
            },
            {
                "match_id": "WC2026-112",
                "round": "Group Stage",
                "date": "2026-06-24",
                "team1": "Group K — Team 2",
                "team2": "Group K — Team 4",
                "kickoff_time": "18:00",
                "match_description": "Group K at Cotton Bowl Stadium.",
            },
            {
                "match_id": "WC2026-113",
                "round": "Group Stage",
                "date": "2026-06-28",
                "team1": "Group L — Team 1",
                "team2": "Group L — Team 3",
                "kickoff_time": "21:00",
                "match_description": "Group L at Cotton Bowl Stadium.",
            },
        ],
    },
}

# ---------------------------------------------------------------------------
# World Cup facts for LLM enrichment context
# ---------------------------------------------------------------------------

WORLD_CUP_FACTS: dict[str, dict[str, Any]] = {
    "metlife": {
        "super_bowls_hosted": 2,
        "record_attendance": 82566,
        "notable_events": ["Super Bowl XLVIII (2014)", "Copa América 2016 Final"],
        "nearest_city": "New York City (8 miles)",
        "fun_fact": "MetLife Stadium will host the most expensive sporting event in history — the 2026 World Cup Final in the New York metro area.",
        "wc2026_significance": "FINAL + Quarterfinal + Opening Match host",
    },
    "sofi": {
        "construction_cost_billions": 5.5,
        "notable_events": ["Super Bowl LVI (2022)", "Super Bowl LXI (2027 planned)"],
        "nearest_city": "Los Angeles (10 miles)",
        "fun_fact": "SoFi Stadium is the most expensive stadium ever built at $5.5 billion.",
        "wc2026_significance": "Semifinal host — one of four venues in the final four",
    },
    "att": {
        "roof_type": "Retractable",
        "video_board_tons": 1200,
        "notable_events": ["Super Bowl XLV (2011)", "NBA All-Star Game"],
        "nearest_city": "Dallas (20 miles)",
        "fun_fact": "AT&T Stadium's center-hung video board weighs 600 tons per side and is the largest in any stadium.",
        "wc2026_significance": "Quarterfinal host — elite eight stage",
    },
    "levis": {
        "solar_panels": 1186,
        "notable_events": ["Super Bowl 50 (2016)", "WrestleMania 31"],
        "nearest_city": "San Francisco (40 miles)",
        "fun_fact": "Levi's Stadium generates 100% of its electricity from solar energy on sunny game days.",
        "wc2026_significance": "Group Stage + Round of 32 host",
    },
    "hardrock": {
        "canopy_area_sqft": 500000,
        "super_bowls_hosted": 5,
        "notable_events": ["Super Bowl LIV (2020)", "Copa América 2016"],
        "nearest_city": "Miami (15 miles)",
        "fun_fact": "Hard Rock Stadium holds the record for most Super Bowls hosted (5) of any stadium.",
        "wc2026_significance": "Semifinal host — one of four venues in the final four",
    },
    "mercedesbenz": {
        "roof_type": "Retractable petal design (8 panels)",
        "halo_board_length_ft": 1075,
        "notable_events": ["Super Bowl LIII (2019)", "College Football Playoff National Championship"],
        "nearest_city": "Atlanta (downtown)",
        "fun_fact": "Mercedes-Benz Stadium's halo video board is the largest continuous video display in the world at 1,075 feet.",
        "wc2026_significance": "Group Stage + Round of 32 host; Atlanta United FC home",
    },
    "arrowhead": {
        "guinness_record": "Loudest outdoor stadium (142.2 dB, 2014)",
        "notable_events": ["AFC Championship games", "Multiple NFL playoff games"],
        "nearest_city": "Kansas City (10 miles)",
        "fun_fact": "Arrowhead Stadium holds the Guinness World Record for loudest outdoor stadium at 142.2 decibels.",
        "wc2026_significance": "Group Stage + Round of 32 host; geographic heart of America",
    },
    "gillette": {
        "mls_team": "New England Revolution",
        "notable_events": ["FIFA friendly internationals", "Multiple Patriots Super Bowl runs"],
        "nearest_city": "Boston (28 miles)",
        "fun_fact": "Gillette Stadium is one of the few NFL stadiums with a resident MLS club, making it soccer-ready for WC2026.",
        "wc2026_significance": "Group Stage + Round of 32 host; strong MLS soccer legacy",
    },
    "lincolnfinancial": {
        "philly_sports_culture": "One of the most passionate fanbases in North American sports",
        "notable_events": ["FIFA World Cup 1994 games (Veterans Stadium)", "International soccer friendlies"],
        "nearest_city": "Philadelphia (South Philly)",
        "fun_fact": "Philadelphia hosted World Cup games in 1994 and returns 32 years later for WC2026.",
        "wc2026_significance": "Group Stage + Round of 32 host",
    },
    "lumenfield": {
        "mls_championships": 4,
        "noise_level": "One of the loudest stadiums in MLS",
        "notable_events": ["MLS Cup Finals", "CONCACAF Gold Cup"],
        "nearest_city": "Seattle (downtown)",
        "fun_fact": "Lumen Field's Sounders FC has won 4 MLS Cups — the venue has the deepest soccer culture of any WC2026 NFL stadium.",
        "wc2026_significance": "Group Stage + Round of 32 host; premier MLS soccer culture",
    },
    "cottonbowl": {
        "age_years": 96,
        "historic_events": ["Red River Showdown (annual Oklahoma vs Texas)", "Cotton Bowl Classic"],
        "nearest_city": "Dallas (Fair Park, 3 miles from downtown)",
        "fun_fact": "Cotton Bowl Stadium is the oldest WC2026 venue by nearly 50 years, dating to 1930 — a remarkable piece of American sports history.",
        "wc2026_significance": "Group Stage only host; historic venue bringing vintage grandeur to WC2026",
    },
}

# ---------------------------------------------------------------------------
# Host-city highlights for /worldcup/cities endpoint
# ---------------------------------------------------------------------------

CITY_HIGHLIGHTS: dict[str, dict[str, str]] = {
    "East Rutherford": {
        "region": "New York Metro Area",
        "highlights": "World's media capital, Times Square, Statue of Liberty, Broadway",
        "timezone": "ET",
    },
    "Inglewood": {
        "region": "Greater Los Angeles",
        "highlights": "Hollywood, Venice Beach, world-class dining, entertainment industry",
        "timezone": "PT",
    },
    "Arlington": {
        "region": "Dallas–Fort Worth Metroplex",
        "highlights": "Deep-in-the-heart Texas culture, Six Flags, AT&T Stadium entertainment district",
        "timezone": "CT",
    },
    "Santa Clara": {
        "region": "San Francisco Bay Area / Silicon Valley",
        "highlights": "Innovation hub, Golden Gate Bridge, Napa Valley wine country",
        "timezone": "PT",
    },
    "Miami Gardens": {
        "region": "Miami–Dade",
        "highlights": "South Beach, Art Deco, vibrant Latin culture, year-round sunshine",
        "timezone": "ET",
    },
    "Atlanta": {
        "region": "Atlanta Metro",
        "highlights": "Civil rights history, world-class food scene, Coca-Cola World HQ",
        "timezone": "ET",
    },
    "Kansas City": {
        "region": "Kansas City Metro",
        "highlights": "BBQ capital of the world, jazz heritage, geographic heart of America",
        "timezone": "CT",
    },
    "Foxborough": {
        "region": "Greater Boston",
        "highlights": "Boston's Freedom Trail, Harvard, MIT, Red Sox, historic harbor",
        "timezone": "ET",
    },
    "Philadelphia": {
        "region": "Greater Philadelphia",
        "highlights": "Liberty Bell, Independence Hall, cheesesteaks, Rocky steps at Art Museum",
        "timezone": "ET",
    },
    "Seattle": {
        "region": "Puget Sound / Pacific Northwest",
        "highlights": "Space Needle, Pike Place Market, coffee culture, stunning mountain scenery",
        "timezone": "PT",
    },
    "Dallas": {
        "region": "Dallas Metro",
        "highlights": "Fair Park, Big Tex, State Fair of Texas, dynamic arts district",
        "timezone": "CT",
    },
}


def get_all_stadiums_summary() -> list[dict[str, Any]]:
    """Return lightweight stadium summaries for map rendering."""
    return [
        {
            "id": s["id"],
            "name": s["name"],
            "city": s["city"],
            "state": s["state"],
            "lat": s["lat"],
            "lng": s["lng"],
            "capacity": s["capacity"],
            "match_count": len(s["matches"]),
            "is_final_venue": s["is_final_venue"],
            "is_semifinal_venue": s["is_semifinal_venue"],
        }
        for s in STADIUMS.values()
    ]


def get_full_schedule() -> list[dict[str, Any]]:
    """Return all matches across all stadiums, sorted by date then kickoff."""
    all_matches: list[dict[str, Any]] = []
    for stadium in STADIUMS.values():
        for match in stadium["matches"]:
            all_matches.append(
                {
                    **match,
                    "stadium_id": stadium["id"],
                    "stadium_name": stadium["name"],
                    "city": stadium["city"],
                    "state": stadium["state"],
                }
            )
    return sorted(all_matches, key=lambda m: (m["date"], m["kickoff_time"]))
