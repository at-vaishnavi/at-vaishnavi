"""Draws the activity panels from live GitHub data. Run by .github/workflows/stats.yml.
Standard library only. Without a token it writes a neutral 'waiting' panel with no numbers."""
import datetime as dt, json, os, random, urllib.request
from theme import *

USER = os.environ.get("PROFILE_USER", "at-vaishnavi")
QUERY = """query($login:String!){user(login:$login){
 contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date contributionCount contributionLevel}}}}
 repositories(first:100,ownerAffiliations:OWNER,isFork:false,privacy:PUBLIC){totalCount nodes{languages(first:10,orderBy:{field:SIZE,direction:DESC}){edges{size node{name}}}}}}}"""
LEVEL = {"NONE": 0, "FIRST_QUARTILE": 1, "SECOND_QUARTILE": 2, "THIRD_QUARTILE": 3, "FOURTH_QUARTILE": 4}


def fetch(token):
    req = urllib.request.Request("https://api.github.com/graphql",
                                 data=json.dumps({"query": QUERY, "variables": {"login": USER}}).encode(),
                                 headers={"Authorization": "bearer " + token, "User-Agent": USER})
    with urllib.request.urlopen(req, timeout=30) as r:
        out = json.load(r)
    if out.get("errors"):
        raise SystemExit(out["errors"])
    return out["data"]["user"]


def summarise(user):
    cal = user["contributionsCollection"]["contributionCalendar"]
    weeks = [[(d["date"], d["contributionCount"], LEVEL[d["contributionLevel"]]) for d in w["contributionDays"]] for w in cal["weeks"]]
    longest = run = 0
    for w in weeks:
        for _, n, _ in w:
            run = run + 1 if n else 0
            longest = max(longest, run)
    langs = {}
    for repo in user["repositories"]["nodes"]:
        for e in repo["languages"]["edges"]:
            langs[e["node"]["name"]] = langs.get(e["node"]["name"], 0) + e["size"]
    total = sum(langs.values()) or 1
    top = sorted(langs.items(), key=lambda kv: -kv[1])[:5]
    return dict(weeks=weeks, total=cal["totalContributions"], longest=longest,
                active=sum(1 for w in weeks for d in w if d[1]), repos=user["repositories"]["totalCount"],
                langs=[(n, s * 100 / total) for n, s in top])


def panel(t, theme, mobile, data):
    W = 600 if mobile else 1200
    cols = 26 if mobile else 53
    cell, gap = (17, 4) if mobile else (16, 4)
    gx, gy = (W - (cols * (cell + gap) - gap)) / 2, 128
    sub = (f"Last {cols} weeks, refreshed daily from the GitHub API." if data else
           "Live numbers appear here after the first workflow run.")
    b = [heading(t, "GitHub activity", sub, 32 if mobile else 48)]
    weeks = data["weeks"][-cols:] if data else [[("", 0, 0)] * 7 for _ in range(cols)]
    random.seed(5)
    for c, week in enumerate(weeks):
        for d, (date, _, lvl) in enumerate(week):
            r = dt.date.fromisoformat(date).isoweekday() % 7 if date else d
            b.append(rect(gx + c * (cell + gap), gy + r * (cell + gap), cell, cell, t["cells"][lvl], 4,
                          f'class="wave" style="animation-delay:{(c*.09+r*.05) % 6 - 6:.2f}s"'))
    y = gy + 7 * (cell + gap) + 24
    if data:
        stats = [(data["total"], "contributions, past year"), (data["active"], "active days"),
                 (data["longest"], "longest streak, in days"), (data["repos"], "public repos, forks excluded")]
        n = 2 if mobile else 4
        sw = (W - (64 if mobile else 96) - (n - 1) * 16) / n
        for i, (v, label) in enumerate(stats):
            x, yy = (32 if mobile else 48) + (i % n) * (sw + 16), y + (i // n) * 108
            b.append(rect(x, yy, sw, 92, t["tile"], 16, f'stroke="{t["line"]}"') + text(x + sw / 2, yy + 48, f"{v:,}", 34, t["deep"], SERIF, "middle", 'font-weight="700"')
                     + text(x + sw / 2, yy + 74, label, 15, t["muted"], anchor="middle"))
        y += (2 if mobile else 1) * 108 + 24
        if data["langs"]:
            x0, full = (32 if mobile else 48), W - (64 if mobile else 96)
            b.append(text(x0, y + 8, "Most-used languages in public repositories", 17, t["ink"], extra='font-weight="600"'))
            shades = ["#1F7A4D", "#5BAE72", "#9CD3A2", "#D3B85C", "#8AA99A"]
            shown, x = sum(p for _, p in data["langs"]), x0
            for i, (_, pct) in enumerate(data["langs"]):
                w = full * pct / shown
                b.append(rect(x, y + 24, max(w - 3, 1), 16, shades[i], 6))
                x += w
            step = full / (2 if mobile else 5)
            for i, (name, pct) in enumerate(data["langs"]):
                lx, ly = x0 + (i % (2 if mobile else 5)) * step, y + 68 + (i // (2 if mobile else 5)) * 28
                b.append(f'<circle cx="{lx+7}" cy="{ly-5}" r="7" fill="{shades[i]}"/>' + text(lx + 22, ly, f"{name} {pct:.1f}%", 16, t["muted"]))
            y += 68 + (56 if mobile else 0)
        H = y + 36
    else:
        H = y + 12
    css = ".wave{animation:wave 6s ease-in-out infinite}@keyframes wave{0%,14%,100%{opacity:1}7%{opacity:.35}}"
    save(f"activity-{'mobile-' if mobile else ''}{theme}", W, int(H), "".join(b), t, css, "GitHub contribution graph and statistics")


def main():
    token = os.environ.get("GITHUB_TOKEN")
    data = summarise(fetch(token)) if token else None
    for theme, t in THEMES.items():
        for mobile in (False, True):
            panel(t, theme, mobile, data)


if __name__ == "__main__":
    main()
