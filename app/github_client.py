import httpx

from app.config import GITHUB_TOKEN, GITHUB_API_BASE


def _get_headers() -> dict:
    headers = {"Accept": "application/vnd.github.v3+json"}
    if GITHUB_TOKEN:
        headers["Authorization"] = f"Bearer {GITHUB_TOKEN}"
    return headers


async def fetch_user(username: str) -> dict:
    async with httpx.AsyncClient() as client:
        resp = await client.get(
            f"{GITHUB_API_BASE}/users/{username}",
            headers=_get_headers(),
        )
        resp.raise_for_status()
        return resp.json()


async def fetch_repos(username: str) -> list[dict]:
    repos = []
    page = 1
    async with httpx.AsyncClient() as client:
        while True:
            resp = await client.get(
                f"{GITHUB_API_BASE}/users/{username}/repos",
                headers=_get_headers(),
                params={"per_page": 100, "page": page, "sort": "updated"},
            )
            resp.raise_for_status()
            data = resp.json()
            if not data:
                break
            repos.extend(data)
            page += 1
            if len(data) < 100:
                break
    return repos


async def fetch_events(username: str) -> list[dict]:
    async with httpx.AsyncClient() as client:
        resp = await client.get(
            f"{GITHUB_API_BASE}/users/{username}/events/public",
            headers=_get_headers(),
            params={"per_page": 100},
        )
        resp.raise_for_status()
        return resp.json()
