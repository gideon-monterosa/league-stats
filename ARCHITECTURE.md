# League of Legends Stats Dashboard - Architecture

## Overview

A full-stack application for collecting, storing, and visualizing League of Legends player statistics.

## System Architecture

```
┌─────────────────┐
│  Riot Games API │
└────────┬────────┘
         │
         ▼
┌─────────────────────────┐
│  Data Collection Layer  │
│  (Python Scripts)       │
│  - Match collector      │
│  - Player stats         │
│  - Champion data        │
└──────────┬──────────────┘
           │
           ▼
┌─────────────────────────┐      ┌──────────┐
│   Database Layer        │◄─────┤  Redis   │
│   (PostgreSQL)          │      │  Cache   │
│   - Players             │      └──────────┘
│   - Matches             │
│   - Stats               │
└──────────┬──────────────┘
           │
           ▼
┌─────────────────────────┐
│   API Layer             │
│   (FastAPI)             │
│   - REST endpoints      │
│   - WebSocket updates   │
└──────────┬──────────────┘
           │
           ▼
┌─────────────────────────┐
│   Frontend Layer        │
│   (SvelteKit)           │
│   - Dashboard           │
│   - Player profiles     │
│   - Match history       │
└─────────────────────────┘
```

## Technology Stack

### Frontend
- **SvelteKit**: Modern framework with SSR, routing, and API endpoints
- **TailwindCSS**: Utility-first CSS framework
- **Chart.js**: Data visualization
- **TypeScript**: Type safety

### Backend
- **FastAPI**: High-performance Python web framework
- **SQLAlchemy**: ORM for database operations
- **Pydantic**: Data validation
- **APScheduler**: Task scheduling for data collection
- **Redis**: Caching and session storage

### Database
- **PostgreSQL**: Primary data store
  - Players table
  - Matches table
  - Match participants table
  - Champions table
  - Stats aggregations

### Development
- **Nix**: Reproducible development environment
- **devenv**: Development environment management
- **Docker Compose**: Local database services

## Project Structure

```
league-stats/
├── backend/
│   ├── src/
│   │   ├── api/              # FastAPI routes
│   │   │   ├── v1/
│   │   │   │   ├── players.py
│   │   │   │   ├── matches.py
│   │   │   │   └── stats.py
│   │   │   └── deps.py       # Dependencies
│   │   ├── collectors/       # Data collection
│   │   │   ├── riot_client.py
│   │   │   ├── match_collector.py
│   │   │   └── player_collector.py
│   │   ├── models/           # Database models
│   │   │   ├── player.py
│   │   │   ├── match.py
│   │   │   └── champion.py
│   │   ├── schemas/          # Pydantic schemas
│   │   ├── services/         # Business logic
│   │   ├── core/             # Config, database
│   │   │   ├── config.py
│   │   │   └── database.py
│   │   └── main.py           # Entry point
│   ├── tests/
│   ├── alembic/              # Database migrations
│   ├── pyproject.toml
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── routes/           # SvelteKit routes
│   │   │   ├── +page.svelte  # Dashboard
│   │   │   ├── players/
│   │   │   └── matches/
│   │   ├── lib/
│   │   │   ├── components/   # Svelte components
│   │   │   ├── stores/       # State management
│   │   │   ├── api/          # API client
│   │   │   └── types/        # TypeScript types
│   │   └── app.html
│   ├── static/
│   ├── package.json
│   ├── svelte.config.js
│   ├── tailwind.config.js
│   └── tsconfig.json
├── infrastructure/
│   ├── docker-compose.yml    # Local services
│   └── postgres/
│       └── init.sql
├── shared/
│   └── types/                # Shared type definitions
├── flake.nix                 # Nix flake
├── devenv.nix                # Development environment
├── .envrc                    # direnv config
└── README.md
```

## Data Flow

### Collection Flow
1. Scheduler triggers data collection (every N minutes)
2. Collector authenticates with Riot API
3. Fetches player data and recent matches
4. Validates and transforms data
5. Stores in PostgreSQL
6. Updates Redis cache

### Request Flow
1. User opens dashboard (SvelteKit frontend)
2. Frontend requests data from FastAPI backend
3. Backend checks Redis cache
4. If miss, queries PostgreSQL
5. Returns data to frontend
6. Frontend renders with Svelte components

## API Endpoints

### Players
- `GET /api/v1/players` - List tracked players
- `GET /api/v1/players/{id}` - Get player details
- `POST /api/v1/players` - Add new player to track
- `GET /api/v1/players/{id}/stats` - Player statistics

### Matches
- `GET /api/v1/matches` - List matches
- `GET /api/v1/matches/{id}` - Match details
- `GET /api/v1/matches/recent` - Recent matches

### Stats
- `GET /api/v1/stats/summary` - Overall statistics
- `GET /api/v1/stats/champions` - Champion statistics

## Database Schema

### Players
```sql
CREATE TABLE players (
    id UUID PRIMARY KEY,
    puuid VARCHAR(78) UNIQUE NOT NULL,
    summoner_name VARCHAR(255) NOT NULL,
    summoner_level INTEGER,
    region VARCHAR(10) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### Matches
```sql
CREATE TABLE matches (
    id UUID PRIMARY KEY,
    match_id VARCHAR(50) UNIQUE NOT NULL,
    game_mode VARCHAR(50),
    game_duration INTEGER,
    game_creation BIGINT,
    region VARCHAR(10),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### Match Participants
```sql
CREATE TABLE match_participants (
    id UUID PRIMARY KEY,
    match_id UUID REFERENCES matches(id),
    player_id UUID REFERENCES players(id),
    champion_id INTEGER,
    kills INTEGER,
    deaths INTEGER,
    assists INTEGER,
    gold_earned INTEGER,
    damage_dealt INTEGER,
    won BOOLEAN,
    role VARCHAR(20),
    lane VARCHAR(20)
);
```

## Configuration

Environment variables:
- `RIOT_API_KEY`: Riot Games API key
- `DATABASE_URL`: PostgreSQL connection string
- `REDIS_URL`: Redis connection string
- `API_HOST`: Backend API host
- `API_PORT`: Backend API port
- `FRONTEND_PORT`: Frontend dev server port

## Development Workflow

1. Install Nix and enable flakes
2. Run `direnv allow` to activate environment
3. Run `devenv up` to start services (PostgreSQL, Redis)
4. In terminal 1: `cd backend && python src/main.py`
5. In terminal 2: `cd frontend && npm run dev`
6. Access dashboard at http://localhost:5173

## Future Enhancements

- [ ] Real-time match tracking
- [ ] Advanced analytics (win rate predictions)
- [ ] Champion recommendations
- [ ] Match replay analysis
- [ ] Social features (compare with friends)
- [ ] Mobile app
