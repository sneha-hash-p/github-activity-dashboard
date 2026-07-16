# GitHub Activity Dashboard

A web dashboard that visualizes any GitHub user's profile, repositories, language usage, and recent activity. Built with FastAPI (backend) and vanilla HTML/CSS/JS (frontend).

## Features

- **User Profile** — Avatar, bio, follower/following counts
- **Repository Stats** — Total repos, stars, and forks at a glance
- **Language Breakdown** — Visual bar chart of most-used languages
- **Top Repositories** — Sorted by stars with metadata
- **Recent Activity** — Latest public events with timestamps
- **Responsive Design** — Works on desktop and mobile

## Tech Stack

- **Backend:** Python 3.12, FastAPI, httpx (async HTTP client)
- **Frontend:** HTML5, CSS3, Vanilla JavaScript
- **Templating:** Jinja2
- **API:** GitHub REST API v3

## Getting Started

### Installation

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### Configuration (Optional)

For higher API rate limits, create a `.env` file with a GitHub personal access token:

```bash
cp .env.example .env
# Edit .env and add your token
```

Without a token, you're limited to 60 requests/hour. With a token: 5,000/hour.

### Run the server

```bash
uvicorn app.main:app --reload
```

Open `http://localhost:8000` in your browser and search for any GitHub username.

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Dashboard UI |
| GET | `/api/dashboard/{username}` | JSON data for a user |

## Screenshots

Enter any GitHub username to see their full activity dashboard with language charts, top repos, and recent events.

## License

MIT
