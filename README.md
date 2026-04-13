# Venue Intelligence App
### 2026 FIFA World Cup USA — Interactive Stadium Intelligence Platform

A full-stack portfolio project combining a **FastAPI** backend, **Claude AI** enrichment, **SerpApi** real-event data, and an **interactive Leaflet.js map** of all 11 USA host stadiums for the 2026 FIFA World Cup.

> Built by **Ivan Orlovic** — Data Analyst @ Apple Maps | MS Computational Data Science | BS Computer Science

---

## Screenshots

> _Add screenshots here after running the app locally._

| Map View | Stadium Detail | Events Tab |
|----------|---------------|------------|
| ![map](docs/map.png) | ![detail](docs/detail.png) | ![events](docs/events.png) |

---

## Architecture

```
Browser (Leaflet Map)
        │
        │  click stadium marker
        ▼
  FastAPI Backend (main.py)
        │
        ├─── Cache Layer (cache.py)
        │         │ hit? serve instantly
        │         │ miss? continue below
        │
        ├─── SerpApi Client (serpapi_client.py)
        │         └── Google Events API
        │              └── Upcoming concerts, games, shows
        │
        └─── Claude LLM (llm_enricher.py)
                  └── claude-sonnet-4-20250514
                       ├── Stadium insight paragraph
                       └── One-line event summaries (batched)
                                │
                                ▼
                    Stadium Panel UI (sidebar)
                    ├── World Cup Matches tab
                    ├── All Events tab
                    └── Stadium Info + AI Insight tab
```

---

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/` | Serve the SPA |
| `GET` | `/stadiums` | All 11 WC2026 stadium map summaries |
| `GET` | `/stadium/{id}` | Full stadium detail + match schedule |
| `GET` | `/stadium/{id}/events` | SerpApi events + Claude enrichment (cached 1h) |
| `GET` | `/stadium/{id}/insight` | Claude stadium insight paragraph (cached 24h) |
| `GET` | `/worldcup/schedule` | Complete WC2026 match schedule sorted by date |
| `GET` | `/worldcup/cities` | Host-city highlights for all 11 cities |
| `GET` | `/health` | Service status + cache hit/miss stats |

### Example responses

**`GET /stadiums`**
```json
{
  "stadiums": [
    {
      "id": "metlife",
      "name": "MetLife Stadium",
      "city": "East Rutherford",
      "state": "NJ",
      "lat": 40.8135,
      "lng": -74.0745,
      "capacity": 82500,
      "match_count": 8,
      "is_final_venue": true,
      "is_semifinal_venue": false
    },
    ...
  ]
}
```

**`GET /stadium/metlife/insight`**
```json
{
  "stadium_id": "metlife",
  "stadium_name": "MetLife Stadium",
  "insight": "MetLife Stadium stands at the absolute pinnacle...",
  "response_time_ms": 1243,
  "cache_hit": false
}
```

---

## Setup

### Prerequisites
- Python 3.11+
- [SerpApi key](https://serpapi.com/) (free tier available)
- [Anthropic API key](https://console.anthropic.com/)

### Installation

```bash
# 1. Clone the repo
git clone <your-repo-url>
cd venue-intelligence-app

# 2. Create virtual environment
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure API keys
cp .env.example .env
# Edit .env and add your real API keys

# 5. Start the server
uvicorn main:app --reload --port 8000

# 6. Open the app
open http://localhost:8000
```

### Environment variables

```
ANTHROPIC_API_KEY=your_anthropic_api_key_here
SERPAPI_KEY=your_serpapi_key_here
```

---

## Running the Performance Evaluator

```bash
# With the server running on port 8000:
python evaluator.py
```

Outputs:
- `evaluation_results.json` — raw machine-readable metrics
- `evaluation_summary.txt` — human-readable report

---

## Performance Results

| Metric | Result |
|--------|--------|
| Event fetch success rate | XX% across 11 venues |
| Average events per venue | X.X |
| Cache miss response time | ~XXXms |
| Cache hit response time | ~Xms |
| Cache speedup | ~XXx faster |
| LLM insight generation | ~XXXXms avg |
| API success rate | XX% across XX requests |

> _Run `python evaluator.py` to populate this table with real numbers._

---

## Project Structure

```
venue-intelligence-app/
├── main.py                 # FastAPI app, all routes
├── serpapi_client.py       # SerpApi Google Events integration
├── llm_enricher.py         # Claude AI enrichment (insights + event summaries)
├── cache.py                # In-memory TTL cache with hit/miss tracking
├── world_cup_data.py       # All WC2026 stadium + match schedule data
├── evaluator.py            # Performance evaluation harness
├── test_venues.py          # 20 test venues (11 WC + 9 major US)
├── static/
│   ├── index.html          # SPA shell
│   ├── style.css           # Dark premium UI styling
│   └── app.js              # Leaflet map + sidebar logic (vanilla JS)
├── requirements.txt
├── .env.example            # Placeholder only — never commit real keys
├── .gitignore
└── README.md
```

---

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | FastAPI (Python) |
| AI Enrichment | Claude claude-sonnet-4-20250514 (Anthropic) |
| Event Data | SerpApi Google Events engine |
| Map | Leaflet.js (OpenStreetMap / CartoDB Dark tiles) |
| Frontend | Vanilla HTML / CSS / JavaScript |
| Caching | In-memory Python dict with TTL |
| Fonts | Inter (Google Fonts) |

---

## Future Work

- **SwiftUI frontend** with native MapKit integration — tap on a 3D stadium POI to see upcoming events inline, leveraging Apple Maps' venue intelligence data pipeline
- **Apple Vision Pro** spatial venue preview — walk through a photorealistic stadium model before the match
- **Real-time match data** — live score overlays using FIFA Live API during WC2026
- **Personalized recommendations** — Claude-powered "best match for you" based on team preference and travel origin
- **Offline support** — pre-cached venue data for in-stadium use with CoreData sync

---

## License

MIT — see [LICENSE](LICENSE)
