# League of Legends Stats Dashboard

A full-stack application for collecting, storing, and visualizing League of Legends player statistics using the Riot Games API.

## Features

- 📊 Track multiple League of Legends players
- 🎮 Automatic match data collection via Riot Games API
- 📈 Detailed player statistics and analytics
- 🎯 Match history with participant details
- 🌐 Modern web dashboard built with SvelteKit
- 🔄 Real-time data updates
- 💾 PostgreSQL database for persistent storage
- ⚡ Redis caching for improved performance

## Tech Stack

### Backend
- **FastAPI** - Modern Python web framework
- **SQLAlchemy** - SQL toolkit and ORM
- **PostgreSQL** - Primary database
- **Redis** - Caching layer
- **Riot Games API** - Data source

### Frontend
- **SvelteKit** - Framework with SSR and routing
- **TailwindCSS** - Utility-first CSS
- **TypeScript** - Type safety
- **Chart.js** - Data visualization

### Development
- **Nix** - Reproducible development environment
- **devenv** - Development environment management
- **Docker Compose** - Local service orchestration

## Architecture

See [ARCHITECTURE.md](./ARCHITECTURE.md) for detailed architecture documentation.

## Prerequisites

1. **Nix with Flakes** - Install Nix and enable flakes:
   ```bash
   # Install Nix
   curl --proto '=https' --tlsv1.2 -sSf -L https://install.determinate.systems/nix | sh -s -- install

   # Flakes are enabled by default with the Determinate Systems installer
   ```

2. **direnv** (optional but recommended):
   ```bash
   # On macOS
   brew install direnv

   # On Linux
   # Install via your package manager
   ```

3. **Riot Games API Key**:
   - Sign up at [Riot Developer Portal](https://developer.riotgames.com/)
   - Generate a development API key

## Quick Start

### 1. Clone and Setup

```bash
# Clone the repository
git clone <your-repo-url>
cd league-stats

# If using direnv
direnv allow

# Otherwise, enter the Nix shell
nix develop
```

### 2. Configure Environment

```bash
# Copy the example environment file
cp .env.example .env

# Edit .env and add your Riot API key
nano .env  # or use your preferred editor
```

Add your Riot API key to the `.env` file:
```env
RIOT_API_KEY=RGAPI-your-actual-key-here
```

### 3. Start Services

The devenv setup will automatically start PostgreSQL and Redis when you run:

```bash
devenv up
```

This starts:
- PostgreSQL on port 5432
- Redis on port 6379
- Backend API on port 8000
- Frontend dev server on port 5173

### 4. Access the Application

- **Frontend Dashboard**: http://localhost:5173
- **API Documentation**: http://localhost:8000/docs
- **API Health Check**: http://localhost:8000/health

## Development Workflow

### Working with the Backend

```bash
# Open a shell in the backend directory
backend-shell

# Run the backend manually
python src/main.py

# Run tests
pytest

# Format code
black src/

# Lint code
ruff src/
```

### Working with the Frontend

```bash
# Open a shell in the frontend directory
frontend-shell

# Run the dev server
npm run dev

# Build for production
npm run build

# Run type checking
npm run check
```

### Database Management

```bash
# Run migrations
db-migrate

# Reset database
db-reset

# Connect to PostgreSQL
psql postgresql://lol_user:lol_password@localhost:5432/league_stats
```

## Project Structure

```
league-stats/
├── backend/               # Python FastAPI backend
│   ├── src/
│   │   ├── api/          # API routes
│   │   ├── collectors/   # Riot API clients
│   │   ├── core/         # Config and database
│   │   ├── models/       # SQLAlchemy models
│   │   ├── schemas/      # Pydantic schemas
│   │   ├── services/     # Business logic
│   │   └── main.py       # Entry point
│   └── requirements.txt
├── frontend/             # SvelteKit frontend
│   ├── src/
│   │   ├── lib/         # Components and utilities
│   │   └── routes/      # Pages and API routes
│   └── package.json
├── infrastructure/       # Docker and database configs
│   ├── docker-compose.yml
│   └── postgres/
├── flake.nix            # Nix flake configuration
├── devenv.nix           # Development environment
└── ARCHITECTURE.md      # Architecture documentation
```

## API Endpoints

### Players
- `GET /api/v1/players` - List all tracked players
- `GET /api/v1/players/{id}` - Get player with statistics
- `POST /api/v1/players` - Add new player to track
- `PATCH /api/v1/players/{id}` - Update player
- `DELETE /api/v1/players/{id}` - Remove player

### Matches
- `GET /api/v1/matches` - List matches
- `GET /api/v1/matches/recent` - Get recent matches
- `GET /api/v1/matches/{id}` - Get match details

## Usage Guide

### Adding a Player

1. Navigate to the Players page
2. Click "Add Player"
3. Enter summoner name and region
4. The system will automatically fetch player data from Riot API

### Viewing Statistics

1. Click on a player from the Players list
2. View their statistics including:
   - Total games, wins, losses
   - Win rate
   - Average KDA (Kills/Deaths/Assists)
   - Favorite champion
   - Recent match history

### Data Collection

The application automatically collects match data for tracked players. You can also trigger manual collection through the API or by implementing a scheduled task.

## Configuration

All configuration is managed through environment variables:

```env
# API Settings
API_HOST=0.0.0.0
API_PORT=8000
DEBUG=true

# Database
DATABASE_URL=postgresql://lol_user:lol_password@localhost:5432/league_stats

# Redis
REDIS_URL=redis://localhost:6379/0

# Riot API
RIOT_API_KEY=your_key_here

# Data Collection
COLLECTION_INTERVAL_MINUTES=10
MAX_MATCHES_PER_PLAYER=20
```

## Troubleshooting

### Database Connection Issues

```bash
# Check if PostgreSQL is running
pg_isready -h localhost -p 5432

# Restart services
devenv up
```

### Riot API Rate Limits

The Riot API has rate limits:
- Development key: 20 requests/second, 100 requests/2 minutes

If you hit rate limits:
- Wait before making more requests
- Consider getting a production API key for higher limits

### Frontend Not Loading

```bash
# Rebuild frontend dependencies
cd frontend
npm install
npm run dev
```

## Testing

### Backend Tests

```bash
cd backend
pytest
```

### Frontend Tests

```bash
cd frontend
npm run test
```

## Deployment

### Backend

1. Build the backend container:
   ```bash
   docker build -t league-stats-backend ./backend
   ```

2. Deploy to your hosting platform (Fly.io, Railway, etc.)

### Frontend

1. Build the frontend:
   ```bash
   cd frontend
   npm run build
   ```

2. Deploy the `build` directory to your static hosting (Vercel, Netlify, etc.)

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Run tests and linting
5. Submit a pull request

## License

MIT License - see LICENSE file for details

## Acknowledgments

- [Riot Games API](https://developer.riotgames.com/) for providing the data
- [FastAPI](https://fastapi.tiangolo.com/) for the excellent Python framework
- [SvelteKit](https://kit.svelte.dev/) for the modern frontend framework
- [Nix](https://nixos.org/) and [devenv](https://devenv.sh/) for reproducible environments

## Support

For issues and questions:
- Open an issue on GitHub
- Check the [ARCHITECTURE.md](./ARCHITECTURE.md) for technical details
- Review the API documentation at http://localhost:8000/docs

## Roadmap

- [ ] Real-time match tracking with WebSockets
- [ ] Advanced analytics and predictions
- [ ] Champion recommendations based on performance
- [ ] Social features (compare with friends)
- [ ] Match replay analysis
- [ ] Mobile application
- [ ] Tournament tracking
- [ ] Detailed champion statistics
