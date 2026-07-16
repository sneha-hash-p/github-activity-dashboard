from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from httpx import HTTPStatusError

from app.github_client import fetch_user, fetch_repos, fetch_events
from app.analytics import compute_language_stats, compute_repo_stats, compute_activity_summary

app = FastAPI(
    title="GitHub Activity Dashboard",
    description="Visualize any GitHub user's activity, repos, and language stats",
    version="1.0.0",
)

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@app.get("/api/dashboard/{username}")
async def get_dashboard_data(username: str):
    try:
        user, repos, events = (
            await fetch_user(username),
            await fetch_repos(username),
            await fetch_events(username),
        )
    except HTTPStatusError as e:
        if e.response.status_code == 404:
            raise HTTPException(status_code=404, detail=f"User '{username}' not found")
        raise HTTPException(status_code=502, detail="GitHub API error")

    return {
        "user": {
            "login": user["login"],
            "name": user.get("name"),
            "avatar_url": user["avatar_url"],
            "bio": user.get("bio"),
            "public_repos": user["public_repos"],
            "followers": user["followers"],
            "following": user["following"],
            "html_url": user["html_url"],
        },
        "languages": compute_language_stats(repos),
        "repos": compute_repo_stats(repos),
        "activity": compute_activity_summary(events),
    }
