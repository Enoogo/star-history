import base64
import html
import json
import math
import os
import re
import time
from datetime import datetime, timedelta, timezone
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen

OWNER = "Enoogo"
BRANCH = "data"
PREFIX = "data"
HEADER = "utc,stars,source\n"
API_URL = os.environ.get("GITHUB_API_URL", "https://api.github.com")
REPOSITORY = os.environ["GITHUB_REPOSITORY"]
TOKEN = os.environ["GH_TOKEN"]
ROOT = API_URL + "/repos/" + REPOSITORY
EXCLUDED = {"eime", "audiomass-android", "wechat-expotter-full",
            "climate-data-processing-scripts", "gun-a-rat-demo2-cracked",
            "star-history"}
DASH_START = "<!-- star-history-dashboard:start -->"
DASH_END = "<!-- star-history-dashboard:end -->"

def api(path, method="GET", body=None, accept="application/vnd.github+json", base=None):
    payload = None if body is None else json.dumps(body).encode()
    request = Request((ROOT if base is None else base) + path,
                      data=payload, method=method, headers={
        "Authorization": "Bearer " + TOKEN,
        "Accept": accept,
        "Content-Type": "application/json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "Enoogo-star-history",
    })
    for attempt in range(5):
        try:
            with urlopen(request, timeout=45) as response:
                raw = response.read()
                return json.loads(raw) if raw else None
        except HTTPError as error:
            if error.code == 404 or error.code == 409 or attempt == 4:
                raise
            if error.code not in (429, 500, 502, 503, 504):
                raise
            time.sleep(2 ** attempt)
        except (URLError, TimeoutError):
            if attempt == 4:
                raise
            time.sleep(2 ** attempt)

def stamp(value):
    return datetime.strptime(value, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)

def load_branch():
    try:
        ref = api("/git/ref/heads/" + BRANCH)
    except HTTPError as error:
        if error.code == 404:
            return None, None
        raise
    parent = ref["object"]["sha"]
    tree = api("/git/commits/" + parent)["tree"]["sha"]
    return parent, tree

def load_history(parent, name):
    if not parent:
        return HEADER
    path = quote(f"{PREFIX}/{name}/star-history.csv", safe="/")
    try:
        file = api("/contents/" + path + "?ref=" + parent)
    except HTTPError as error:
        if error.code == 404:
            return HEADER
        raise
    return base64.b64decode(file["content"]).decode("ascii")

def parse(text):
    if not text.startswith(HEADER) or not text.endswith("\n"):
        raise ValueError("Invalid history")
    rows = []
    for line in text.splitlines()[1:]:
        when, total, source = line.split(",")
        moment = stamp(when)
        if (not total.isdecimal() or source not in ("estimated", "observed")
                or (rows and moment < rows[-1][0])
                or (rows and rows[-1][2] == "observed" and source != "observed")):
            raise ValueError("Invalid history row")
        rows.append((moment, int(total), source))
    return rows

def initial_history(info, text, now):
    total = info["stargazers_count"]
    if total < 0:
        raise ValueError("Invalid star count")
    text += info["created_at"].replace("+00:00", "Z") + ",0,estimated\n"
    times = []
    for page in range(1, (total + 99) // 100 + 1):
        try:
            stars = api(f"/repos/{OWNER}/{quote(info['name'], safe='')}/stargazers?per_page=100&page={page}",
                        accept="application/vnd.github.star+json", base=API_URL)
        except HTTPError as error:
            if error.code in (403, 404):
                times = []
                break
            raise
        times.extend(item["starred_at"] for item in stars if item.get("starred_at"))
    if len(times) == total:
        for count, when in enumerate(sorted(times), 1):
            text += f"{when},{count},estimated\n"
    return text + f"{now:%Y-%m-%dT%H:%M:%SZ},{total},observed\n"

def snapshot(name, text, info, now, first):
    total = info.get("stargazers_count")
    if type(total) is not int or total < 0:
        raise ValueError("Invalid star count for " + name)
    if first or text == HEADER:
        return initial_history(info, text, now)
    rows = parse(text)
    if rows and rows[-1][0].date() == now.date() and rows[-1][1] == total:
        return text
    return text + f"{now:%Y-%m-%dT%H:%M:%SZ},{total},observed\n"

def chart(repo, rows, dark):
    bg, fg, muted, grid, line, accent = (
        ("#0d1117", "#f0f6fc", "#9daab9", "#29313b", "#54d6bc", "#ffca58")
        if dark else ("#ffffff", "#162336", "#576879", "#e2e8ee", "#008573", "#d28a0b"))
    start, end = rows[0][0], rows[-1][0]
    start = min(start, end - timedelta(days=1))
    span = max(1, (end - start).total_seconds())
    peak = max(1, max(row[1] for row in rows))
    unit = 10 ** max(0, math.floor(math.log10(peak / 4)))
    step = next(k * unit for k in (1, 2, 3, 5, 10) if k * unit * 4 >= peak)
    top = max(2, math.ceil(peak / step)) * step
    left, right, bottom = 88, 884, 238
    def xy(moment, count):
        return (round(left + (right-left) * (moment-start).total_seconds()/span, 2),
                round(bottom - 162 * count/top, 2))
    label = html.escape(repo)
    total = rows[-1][1]
    out = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 310" width="920" height="310" role="img">',
        f"<title>{label} · {total:,} {'star' if total == 1 else 'stars'} · {end:%Y-%m-%d} UTC</title>",
        f'<rect x=".5" y=".5" width="919" height="309" rx="14" fill="{bg}" stroke="{grid}"/>',
        '<g font-family="system-ui, sans-serif" font-size="14">',
        f'<path fill="{accent}" transform="translate(27 22)" d="M12 0l3.6 7.7 8.4 1.1-6.2 5.9 1.6 8.3-7.4-4-7.4 4 1.6-8.3L0 8.8l8.4-1.1Z"/>',
        f'<text x="64" y="40" fill="{fg}" font-weight="600" font-size="18">{label}</text>',
        f'<text x="890" y="41" text-anchor="end" font-size="22" font-weight="650" fill="{fg}">{total:,} {"star" if total == 1 else "stars"}</text>',
    ]
    for tick in range(0, top + 1, step):
        _, y = xy(start, tick)
        out += [f'<path d="M{left} {y}H{right}" stroke="{grid}"/>',
                f'<text x="75" y="{y+5}" fill="{muted}" text-anchor="end">{tick:,}</text>']
    ticks = min(5, max(1, (end.date() - start.date()).days))
    for index in range(ticks + 1):
        moment = start + (end-start) * index / ticks
        x, _ = xy(moment, 0)
        anchor = "end" if index == ticks else ("start" if index == 0 else "middle")
        out.append(f'<text x="{x}" y="262" fill="{muted}" text-anchor="{anchor}">{moment:%Y-%m-%d}</text>')
    for estimated in (True, False):
        parts, active = [], False
        for previous, row in zip(rows, rows[1:]):
            gap = (row[0].date() - previous[0].date()).days > 1 and previous[2] == "observed"
            if (previous[2] == "estimated" or gap) != estimated:
                active = False
                continue
            if not active:
                x, y = xy(previous[0], previous[1])
                parts.append(f"M{x} {y}")
                active = True
            x, y = xy(row[0], row[1])
            parts.append(f"L{x} {y}" if gap else f"H{x}V{y}")
        if parts:
            dash = ' stroke-dasharray="6 5"' if estimated else ""
            out.append(f'<path d="{"".join(parts)}" stroke="{line}" stroke-width="3" stroke-linejoin="round" fill="none"{dash}/>')
    x, y = xy(rows[-1][0], rows[-1][1])
    out += [
        f'<circle cx="{x}" cy="{y}" r="5.5" fill="{line}" stroke="{bg}" stroke-width="2"/>',
        f'<path d="M30 288h28M164 288h28" fill="none" stroke="{line}" stroke-width="3"/>',
        f'<path d="M164 288h28" stroke="{bg}" stroke-width="4" stroke-dasharray="4 6"/>',
        f'<text x="66" y="293" fill="{muted}">Observed</text>',
        f'<text x="202" y="293" fill="{muted}">Estimated / gap</text>',
        f'<text x="890" y="293" text-anchor="end" fill="{muted}">Updated {end:%Y-%m-%d %H:%M} UTC</text>',
        "</g></svg>",
    ]
    return "\n".join(out) + "\n"

def tracked_names(config):
    names = []
    try:
        for page in range(1, 20):
            items = api(f"/users/{OWNER}/repos?per_page=100&page={page}",
                        base=API_URL)
            for item in items:
                if not item.get("private") and item["name"].lower() not in EXCLUDED:
                    names.append(item["name"])
            if len(items) < 100:
                break
        if names:
            return sorted(set(names), key=str.casefold)
    except (HTTPError, URLError, TimeoutError):
        pass
    return config["repos"]

def dashboard_block(names):
    rows = []
    for name in names:
        safe = html.escape(name, quote=True)
        repo_url = "https://github.com/" + OWNER + "/" + name
        image = "https://raw.githubusercontent.com/" + OWNER + \
                "/star-history/data/data/" + name + "/star-history.svg"
        rows.append(
            f'<details><summary><a href="{repo_url}">{safe}</a></summary>\n\n'
            f'<a href="{image}"><img src="{image}" alt="{safe} star history" width="900" loading="lazy"></a>\n\n'
            "</details>"
        )
    return (
        DASH_START + "\n\n## Repository charts\n\n"
        "The charts below read from the data branch. The centralized workflow "
        "updates the data branch twice a day in UTC.\n\n" +
        "\n\n".join(rows) + "\n\n" + DASH_END
    )

def sync_dashboard(names):
    file = api("/contents/README.md?ref=main")
    text = base64.b64decode(file["content"]).decode("utf8")
    match = re.search(re.escape(DASH_START) + r"(.*?)" +
                      re.escape(DASH_END), text, re.S)
    current = []
    if match:
        current = re.findall(
            r'<summary><a href="https://github\.com/' + re.escape(OWNER) +
            r'/([^"]+)">', match.group(1))
    if current == names:
        return False
    if match:
        new_text = text[:match.start()] + dashboard_block(names) + text[match.end():]
    else:
        new_text = text.rstrip() + "\n\n" + dashboard_block(names) + "\n"
    api("/contents/README.md", method="PUT", json={
        "message": "Refresh centralized star history dashboard",
        "content": base64.b64encode(new_text.encode("utf8")).decode("ascii"),
        "sha": file["sha"],
        "branch": "main",
    })
    return True

def main():
    config = json.load(open("tracked-repos.json", encoding="utf-8"))
    parent, base_tree = load_branch()
    now = datetime.now(timezone.utc).replace(microsecond=0)
    changed, manifest = {}, []
    names = tracked_names(config)
    dashboard_changed = sync_dashboard(names)
    if dashboard_changed:
        print("Dashboard list refreshed")
    for name in names:
        info = api("/repos/" + OWNER + "/" + quote(name, safe=""), base=API_URL)
        if info.get("private"):
            continue
        old = load_history(parent, name)
        new = snapshot(name, old, info, now, parent is None)
        rows = parse(new)
        manifest.append({"name": name, "stars": rows[-1][1],
                         "updated": rows[-1][0].strftime("%Y-%m-%dT%H:%M:%SZ")})
        if new != old:
            prefix = f"{PREFIX}/{name}/star-history"
            changed[prefix + ".csv"] = new
            changed[prefix + ".svg"] = chart(name, rows, False)
            changed[prefix + "-dark.svg"] = chart(name, rows, True)
    index = json.dumps({"updated": now.strftime("%Y-%m-%dT%H:%M:%SZ"),
                        "repos": manifest}, indent=2) + "\n"
    changed[PREFIX + "/index.json"] = index
    if not changed:
        print("No history changed")
        return
    tree = [{"path": path, "mode": "100644", "type": "blob", "content": content}
            for path, content in changed.items()]
    payload = {"tree": tree}
    if base_tree:
        payload["base_tree"] = base_tree
    new_tree = api("/git/trees", "POST", payload)
    commit = api("/git/commits", "POST", {
        "message": f"Record star history on {now:%Y-%m-%d} UTC",
        "tree": new_tree["sha"], "parents": [parent] if parent else []})
    if parent:
        api("/git/refs/heads/" + BRANCH, "PATCH",
            {"sha": commit["sha"], "force": False})
    else:
        api("/git/refs", "POST",
            {"ref": "refs/heads/" + BRANCH, "sha": commit["sha"]})
    print("Updated", len(changed), "files in", commit["sha"])

if __name__ == "__main__":
    main()
