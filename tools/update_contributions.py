"""Rewrite the contributions section and the numbers table of README.md, the full list in CONTRIBUTIONS.md, and the two count boxes under the hero, from GitHub's own data.

GITHUB_TOKEN=... python3 tools/update_contributions.py [--issue-body FILE]

--issue-body FILE  if a merge has no description yet, write the list there as Markdown, for the workflow's issue.

Counts pull requests by davidcelekli in other people's projects, with each project's stars, and sorts by stars.
Descriptions of merged ones come from tools/contributions.json; a new merge shows its own title until one is written.
On any doubt about the data it stops and leaves README.md as it was. Standard library only.
"""
import argparse
import datetime
import html
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path
from zoneinfo import ZoneInfo

AUTHOR = "davidcelekli"
OWN = {"davidcelekli", "rudycelekli"}  # not upstream work
PAPERWORK = {"espocrm/cla"}  # a licence sign-up
ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
CONTRIBUTIONS = ROOT / "CONTRIBUTIONS.md"
STATS = ROOT / "stats.json"  # the same counts for machines: davidcelekli.com reads it live
THEMES_URL = "https://davidcelekli.github.io/#upstream"
# GitRanks draws the rank into the badge itself and updates it; the alt text is the wording David chose for it.
RANK_BADGE = ('<a href="https://gitranks.com/profile/davidcelekli"><img src="https://gitranks.com/badge/user/davidcelekli/rank.svg?by=contributions" '
              'alt="davidcelekli on GitRanks: contrib rank #4,806 · top 0.5%"></a>')
START, END = "<!-- contributions:start -->", "<!-- contributions:end -->"
GLANCE = ("<!-- glance:start -->", "<!-- glance:end -->")
API = "https://api.github.com"
# github.io keeps every pull request with its open, merge and close times; the merge rate and speed come from it.
RECORD_URL = "https://davidcelekli.github.io/data/record.json"
_repos = {}


def call(request):
    """Send a request to GitHub, retrying once on a timeout, a server error or the search rate limit."""
    for attempt in (1, 2):
        try:
            with urllib.request.urlopen(request, timeout=60) as reply:
                return json.load(reply)
        except (TimeoutError, OSError) as error:  # urllib's HTTP and network errors are OSErrors
            code = getattr(error, "code", 500)
            if attempt == 2 or code not in (403, 429) and code < 500:
                raise
            time.sleep(61 if code in (403, 429) else 5)


def headers(token=True):
    h = {"User-Agent": "profile-readme", "Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28"}
    if token and os.environ.get("GITHUB_TOKEN"):
        h["Authorization"] = f"Bearer {os.environ['GITHUB_TOKEN']}"
    return h


def rest(path):
    """GET from GitHub's REST API without a token. Search under the Actions token, REST or GraphQL, returned only a
    fraction of these public pull requests (0 of 127 merged, 47 of 210 open on 23 Dec 2026), while an anonymous
    search returns them all. The few searches a run makes fit the anonymous limit of 10 a minute."""
    return call(urllib.request.Request(API + path, headers=headers(token=False)))


def record():
    """github.io's record of every pull request, or None if it can't be read: the README then goes without the two rows."""
    try:
        return call(urllib.request.Request(RECORD_URL, headers={"User-Agent": "profile-readme"}))
    except (OSError, ValueError):
        return None


def pace(rec):
    """Share of decided pull requests (merged or closed unmerged) that merged, and the median hours from opening to merge."""
    if not rec or not rec.get("merged"):
        return None
    when = lambda s: datetime.datetime.fromisoformat(s.replace("Z", "+00:00"))
    hours = sorted((when(p["merged"]) - when(p["created"])).total_seconds() / 3600 for p in rec["merged"])
    middle = len(hours) // 2
    median = hours[middle] if len(hours) % 2 else (hours[middle - 1] + hours[middle]) / 2
    merged, closed = len(rec["merged"]), len(rec.get("closed", []))
    return (f"{round(100 * merged / (merged + closed))}% ({merged:,} of {merged + closed:,})", f"{median:.1f} hours")


def graphql(query):
    data = call(urllib.request.Request(API + "/graphql", json.dumps({"query": query}).encode(), headers()))
    if data.get("errors"):
        sys.exit(f"GitHub returned errors: {data['errors']}")
    return data["data"]


def repositories(names):
    """Canonical name, stars and visibility of each project, fifty to a request."""
    todo = sorted(set(names) - set(_repos))
    for start in range(0, len(todo), 50):
        chunk = todo[start:start + 50]
        fields = " ".join(f'r{i}: repository(owner: {json.dumps(n.split("/")[0])}, name: {json.dumps(n.split("/")[1])}) '
                          "{ nameWithOwner stargazerCount isPrivate owner { login } }" for i, n in enumerate(chunk))
        data = graphql(f"query {{ {fields} }}")
        for i, n in enumerate(chunk):
            if not data.get(f"r{i}"):
                sys.exit(f"could not read {n}; README.md left as it was")
            _repos[n] = data[f"r{i}"]
    return _repos


def pull_requests(state):
    query = f"author:{AUTHOR} type:pr is:{state} is:public -user:{' -user:'.join(sorted(OWN))}"
    found, page = {}, 1
    while True:
        data = rest("/search/issues?" + urllib.parse.urlencode({"q": query, "sort": "created", "order": "asc", "per_page": 100, "page": page}))
        if data.get("incomplete_results"):
            sys.exit(f"{state}: GitHub search timed out; README.md left as it was")
        found.update({item["html_url"]: item for item in data["items"]})
        if len(data["items"]) < 100 or len(found) >= data["total_count"]:
            break
        page += 1
    if len(found) != data["total_count"]:
        sys.exit(f"{state}: read {len(found)} of {data['total_count']}; README.md left as it was")
    names = {item["html_url"]: item["repository_url"].split("/repos/", 1)[1] for item in found.values()}
    repos = repositories(n for n in names.values() if n not in PAPERWORK)
    prs = []
    for item in found.values():
        name = names[item["html_url"]]
        if name in PAPERWORK:
            continue
        repo = repos[name]
        if not repo["isPrivate"]:
            prs.append({"number": item["number"], "title": item["title"], "url": item["html_url"], "repository": repo})
    return prs


def by_project(prs):
    """[(repository, its pull requests newest first)], most stars first."""
    groups = {}
    for pr in prs:
        groups.setdefault(pr["repository"]["nameWithOwner"], []).append(pr)
    rows = [(g[0]["repository"], sorted(g, key=lambda p: -p["number"])) for g in groups.values()]
    return sorted(rows, key=lambda r: (-r[0]["stargazerCount"], r[0]["nameWithOwner"].lower()))


def stars(n):
    return f"{n / 1000:.1f}k" if n >= 1000 else str(n)


def plain(text):
    """A pull request title, safe inside a table cell."""
    for a, b in (("\\", "\\\\"), ("|", "\\|"), ("<", "&lt;"), ("[", "\\["), ("]", "\\]"), ("\n", " "), ("@", "@&#8203;")):
        text = text.replace(a, b)
    return text


def count(n, one):
    return f"{n} {one}" if n == 1 else f"{n} {one}s"


def open_rows(rows):
    out = ["| Project | Stars | Open |", "|:--|--:|--:|"]
    for repo, prs in rows:
        name = repo["nameWithOwner"]
        out.append(f"| [{name}](https://github.com/{name}) | {stars(repo['stargazerCount'])} | "
                   f"[{len(prs)}](https://github.com/{name}/pulls?q=is%3Apr+is%3Aopen+author%3A{AUTHOR}) |")
    return out


def merged_rows(m, notes):
    out = ["| Project | Stars | What was wrong, or missing |", "|:--|--:|:--|"]
    for repo, prs in m:
        name = repo["nameWithOwner"]
        lines = [f"{describe(p, notes)} [#{p['number']}]({p['url']})" for p in prs]
        out.append(f"| **[{notes['names'].get(name, name)}](https://github.com/{name})** | {stars(repo['stargazerCount'])} | {'<br>'.join(lines)} |")
    return out


def describe(pr, notes):
    return notes["merged"].get(f"{pr['repository']['nameWithOwner']}#{pr['number']}") or plain(pr["title"])


def totals(merged, opened, m, o, today):
    return (f"**{count(len(merged), 'pull request')} merged across {count(len(m), 'project')}, and {len(opened)} open across "
            f"{count(len(o), 'project')}.** Most fix a wrong result at its cause; the rest add tests, features or reference "
            f"material a project was missing. <sub>Counts and stars update daily from GitHub, last on {today:%B} {today.day}, {today.year}.</sub>")


def folded(rows, notes, verb, text):
    """One collapsed entry per project, most stars first; opened, it lists each pull request with its line."""
    out = []
    for repo, prs in rows:
        name = repo["nameWithOwner"]
        out += ["<details>", f"<summary><strong>{html.escape(notes['names'].get(name, name))}</strong> · "
                f"{stars(repo['stargazerCount'])} stars · {len(prs)} {verb}</summary>", "",
                f"[{name}](https://github.com/{name})", "",
                *(f"- {text(p)} [#{p['number']}]({p['url']})" for p in prs), "", "</details>", ""]
    return out


def section(merged, opened, notes, today):
    """The README block: totals, every merged project by stars with what each fix did, then every open project folded by stars."""
    m, o = by_project(merged), by_project(opened)
    out = [totals(merged, opened, m, o, today), "", "### Merged, by project stars", "", *merged_rows(m, notes),
           "", "### Open for review, by project stars", "",
           "<details>", f"<summary><strong>All {count(len(opened), 'open pull request')}, by project stars</strong> "
           f"({count(len(o), 'project')})</summary>", "",
           *folded(o, notes, "open", lambda p: plain(p["title"])), "</details>",
           "", f"[Every merged fix in one table]({CONTRIBUTIONS.name}) · "
           f"[The same fixes by theme]({THEMES_URL}) · [The six rules they apply](#where-the-fixes-come-from)"]
    return "\n".join(out)


def contributions_page(merged, opened, notes, today):
    """CONTRIBUTIONS.md: every merged pull request with its description, and every project with one open."""
    m, o = by_project(merged), by_project(opened)
    return "\n".join(["# Upstream contributions", "", "<!-- Written by tools/update_contributions.py every day. Edit tools/contributions.json instead. -->", "",
                      totals(merged, opened, m, o, today), "",
                      f"Back to [the profile](README.md) · [The same fixes grouped by theme]({THEMES_URL})", "",
                      "## Merged, by project stars", "", *merged_rows(m, notes), "",
                      "## Open for review", "", *open_rows(o), ""])


def glance(merged, opened, notes, today, speed=None):
    """The numbers table near the top, with the GitRanks rank badge as its first row. The last row's non-breaking spaces keep the value column wide enough that phones don't shrink the badge to half size. Stars are counted once per project; they are the projects' reach, not mine."""
    m, o = by_project(merged), by_project(opened)
    reach = {r["nameWithOwner"]: r["stargazerCount"] for r, _ in m + o}
    rows = [("Years in revenue operations", notes["years"].replace(" years", "")),
            ("Merged pull requests", f"{len(merged):,} across {count(len(m), 'project')}"),
            ("Open pull requests", f"{len(opened):,} across {count(len(o), 'project')}"),
            *([("Decided pull requests merged", speed[0]), ("Median time to merge", speed[1])] if speed else []),
            ("Stars of projects I've merged into", f"{sum(r['stargazerCount'] for r, _ in m):,}"),
            ("Stars of all projects I've contributed to", f"{sum(reach.values()):,}&nbsp;across&nbsp;{count(len(reach), 'project')}")]
    return "\n".join(["<table>", '<tr><th align="left">Measure</th><th align="right">Value</th></tr>', f'<tr><td>GitHub Badge</td><td align="right">{RANK_BADGE}</td></tr>',
                      *(f'<tr><td>{a}</td><td align="right">{b}</td></tr>' for a, b in rows), "</table>", "",
                      f"<sub>From GitHub's public API, updated daily, last on {today:%B} {today.day}, {today.year}; the rank is GitRanks' own badge"
                      f"{'; merge rate and time from the record on davidcelekli.github.io' if speed else ''}. "
                      "Stars show each project's reach, not personal credit; a project is counted once.</sub>"])


def stats(merged, opened, today):
    """stats.json: the counts and star reach the README shows, for sites and agents to read without parsing Markdown."""
    m, o = by_project(merged), by_project(opened)
    reach = {r["nameWithOwner"]: r["stargazerCount"] for r, _ in m + o}
    return {"merged": len(merged), "mergedProjects": len(m), "open": len(opened), "openProjects": len(o),
            "starsMerged": sum(r["stargazerCount"] for r, _ in m), "starsAll": sum(reach.values()),
            "projectsAll": len(reach), "updated": today.isoformat()}


def replace(text, markers, new):
    start, end = markers
    if text.count(start) != 1 or text.count(end) != 1 or text.index(start) > text.index(end):
        sys.exit(f"README.md needs one {start} and one {end}, in that order")
    return f"{text.split(start)[0]}{start}\n{new}\n{end}{text.split(end)[1]}"


def stamp_boxes(text, counts):
    """Put each count in its box's image address, so a new count is a new address and no browser shows a cached old one."""
    for box, n in counts.items():
        text, found = re.subn(rf"\./assets/box-{box}(-mobile)?\.svg(\?v=\d+)?", rf"./assets/box-{box}\g<1>.svg?v={n}", text)
        if found != 2:
            sys.exit(f"README.md should show the {box} box twice (wide and narrow), found {found}")
    return text


def draw_counts(counts):
    """Write the merged and open boxes. Shapes come from make_assets.py; only the number changes here."""
    data = json.loads((ROOT / "tools" / "count_boxes.json").read_text())
    for file, box in data["boxes"].items():
        number, k = str(counts[box["count"]]), box["size"] / 1000
        x, paths = 0, []
        for ch in number:
            outline, advance = data["digits"][ch]
            paths.append(f'<path transform="translate({x})" d="{outline}"/>')
            x += advance
        drawn = (f'<g fill="{box["fill"]}" transform="translate({box["x"] - x * k / 2:.1f} {box["y"]}) scale({k} {-k})">'
                 f'{"".join(paths)}</g>')
        (ROOT / "assets" / file).write_text(box["svg"].replace("<!-- count -->", drawn).replace("NUMBER", number))


def key(pr):
    return f"{pr['repository']['nameWithOwner']}#{pr['number']}"


def undescribed(merged, notes):
    return [pr for pr in merged if key(pr) not in notes["merged"]]


def issue_body(missing):
    rows = "\n".join(f"- [{key(pr)}]({pr['url']}) {pr['title']}" for pr in missing)
    return (f"These merged pull requests have no plain-language description yet, so the README shows their own titles.\n\n{rows}\n\n"
            "Add each to `merged` in `tools/contributions.json` (and the project to `names` if it is new). "
            "Pushing that file refreshes the README.\n")


def main(argv=None, today=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--issue-body", type=Path)
    args = parser.parse_args(argv)
    notes = json.loads((ROOT / "tools" / "contributions.json").read_text())
    merged, opened = pull_requests("merged"), pull_requests("open")
    if len(merged) < 0.8 * len(notes["merged"]) or not opened:
        sys.exit(f"only {len(merged)} merged and {len(opened)} open found; README.md left as it was")
    missing = undescribed(merged, notes)
    if args.issue_body and missing:
        args.issue_body.write_text(issue_body(missing))
    today = today or datetime.datetime.now(ZoneInfo("America/New_York")).date()  # the same calendar as github.io
    text = replace(README.read_text(), (START, END), section(merged, opened, notes, today))
    text = replace(text, GLANCE, glance(merged, opened, notes, today, pace(record())))
    README.write_text(stamp_boxes(text, {"merged": len(merged), "open": len(opened)}))
    CONTRIBUTIONS.write_text(contributions_page(merged, opened, notes, today))
    draw_counts({"merged": len(merged), "open": len(opened)})
    STATS.write_text(json.dumps(stats(merged, opened, today), indent=1) + "\n")
    for pr in missing:
        print(f"no description yet for {key(pr)}: {pr['title']}")
    print(f"{len(merged)} merged, {len(opened)} open")


if __name__ == "__main__":
    main()
