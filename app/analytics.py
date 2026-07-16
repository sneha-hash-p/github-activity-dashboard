from collections import Counter


def compute_language_stats(repos: list[dict]) -> dict[str, int]:
    counter = Counter()
    for repo in repos:
        lang = repo.get("language")
        if lang:
            counter[lang] += 1
    return dict(counter.most_common(10))


def compute_repo_stats(repos: list[dict]) -> dict:
    total_stars = sum(r.get("stargazers_count", 0) for r in repos)
    total_forks = sum(r.get("forks_count", 0) for r in repos)
    top_repos = sorted(repos, key=lambda r: r.get("stargazers_count", 0), reverse=True)[:5]

    return {
        "total_repos": len(repos),
        "total_stars": total_stars,
        "total_forks": total_forks,
        "top_repos": [
            {
                "name": r["name"],
                "stars": r["stargazers_count"],
                "forks": r["forks_count"],
                "language": r.get("language", "N/A"),
                "url": r["html_url"],
            }
            for r in top_repos
        ],
    }


def compute_activity_summary(events: list[dict]) -> dict:
    event_types = Counter(e["type"] for e in events)
    recent = events[:10]

    return {
        "total_recent_events": len(events),
        "event_breakdown": dict(event_types.most_common()),
        "recent_activity": [
            {
                "type": e["type"],
                "repo": e.get("repo", {}).get("name", "unknown"),
                "created_at": e["created_at"],
            }
            for e in recent
        ],
    }
