const searchInput = document.getElementById("username-input");
const searchBtn = document.getElementById("search-btn");
const loading = document.getElementById("loading");
const errorDiv = document.getElementById("error");
const dashboard = document.getElementById("dashboard");

searchBtn.addEventListener("click", () => fetchDashboard());
searchInput.addEventListener("keypress", (e) => {
    if (e.key === "Enter") fetchDashboard();
});

async function fetchDashboard() {
    const username = searchInput.value.trim();
    if (!username) return;

    loading.style.display = "block";
    errorDiv.style.display = "none";
    dashboard.style.display = "none";

    try {
        const resp = await fetch(`/api/dashboard/${username}`);
        if (!resp.ok) {
            const data = await resp.json();
            throw new Error(data.detail || "Failed to fetch data");
        }
        const data = await resp.json();
        renderDashboard(data);
    } catch (err) {
        errorDiv.textContent = err.message;
        errorDiv.style.display = "block";
    } finally {
        loading.style.display = "none";
    }
}

function renderDashboard(data) {
    renderProfile(data.user);
    renderStats(data.repos);
    renderLanguages(data.languages);
    renderTopRepos(data.repos.top_repos);
    renderActivity(data.activity);
    dashboard.style.display = "block";
}

function renderProfile(user) {
    document.getElementById("avatar").src = user.avatar_url;
    document.getElementById("profile-name").textContent = user.name || user.login;
    document.getElementById("profile-login").textContent = `@${user.login}`;
    document.getElementById("profile-bio").textContent = user.bio || "";
    document.getElementById("profile-link").href = user.html_url;
    document.getElementById("followers").textContent = user.followers;
    document.getElementById("following").textContent = user.following;
    document.getElementById("public-repos").textContent = user.public_repos;
}

function renderStats(repos) {
    document.getElementById("total-repos").textContent = repos.total_repos;
    document.getElementById("total-stars").textContent = repos.total_stars;
    document.getElementById("total-forks").textContent = repos.total_forks;
}

function renderLanguages(languages) {
    const container = document.getElementById("lang-bars");
    const maxCount = Math.max(...Object.values(languages), 1);

    container.innerHTML = Object.entries(languages)
        .map(([lang, count]) => `
            <div class="lang-item">
                <span class="name">${lang}</span>
                <div class="bar">
                    <div class="bar-fill" style="width: ${(count / maxCount) * 100}%"></div>
                </div>
                <span class="count">${count}</span>
            </div>
        `)
        .join("");
}

function renderTopRepos(repos) {
    const list = document.getElementById("top-repos");
    list.innerHTML = repos
        .map(r => `
            <li>
                <a href="${r.url}" target="_blank">${r.name}</a>
                <div class="repo-meta">
                    ⭐ ${r.stars} · 🍴 ${r.forks} · ${r.language}
                </div>
            </li>
        `)
        .join("");
}

function renderActivity(activity) {
    const list = document.getElementById("activity-list");
    list.innerHTML = activity.recent_activity
        .map(e => `
            <li>
                <span class="event-type">${formatEventType(e.type)}</span>
                ${e.repo}
                <span style="color: #8b949e; font-size: 0.8rem; margin-left: 0.5rem;">
                    ${timeAgo(e.created_at)}
                </span>
            </li>
        `)
        .join("");
}

function formatEventType(type) {
    return type.replace("Event", "").replace(/([A-Z])/g, " $1").trim();
}

function timeAgo(dateStr) {
    const diff = Date.now() - new Date(dateStr).getTime();
    const mins = Math.floor(diff / 60000);
    if (mins < 60) return `${mins}m ago`;
    const hours = Math.floor(mins / 60);
    if (hours < 24) return `${hours}h ago`;
    const days = Math.floor(hours / 24);
    return `${days}d ago`;
}
