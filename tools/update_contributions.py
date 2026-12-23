"""Rewrite the contributions section and the numbers table of README.md, and the two count boxes under the hero, from GitHub's own data.

GITHUB_TOKEN=... python3 tools/update_contributions.py [--issue-body FILE]

--issue-body FILE  if a merge has no description yet, write the list there as Markdown, for the workflow's issue.

Counts pull requests by davidcelekli in other people's projects, with each project's stars, and sorts by stars.
Descriptions of merged ones come from tools/contributions.json; a new merge shows its own title until one is written.
On any doubt about the data it stops and leaves README.md as it was. Standard library only.
"""
import argparse
import datetime
import json
import os
import re
import sys
import urllib.request
from pathlib import Path

AUTHOR = "davidcelekli"
OWN = {"davidcelekli", "rudycelekli"}  # not upstream work
PAPERWORK = {"espocrm/cla"}  # a licence sign-up
TOP_OPEN = 10
ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
START, END = "<!-- contributions:start -->", "<!-- contributions:end -->"
GLANCE = ("<!-- glance:start -->", "<!-- glance:end -->")
QUERY = """query($q: String!, $after: String) { search(query: $q, type: ISSUE, first: 100, after: $after) {
  issueCount pageInfo { hasNextPage endCursor }
  nodes { ... on PullRequest { number title url repository { nameWithOwner stargazerCount isPrivate owner { login } } } } } }"""


def graphql(variables):
    body = json.dumps({"query": QUERY, "variables": variables}).encode()
    request = urllib.request.Request("https://api.github.com/graphql", body, {
        "Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}", "User-Agent": "profile-readme"})
    with urllib.request.urlopen(request, timeout=60) as reply:
        data = json.load(reply)
    if data.get("errors"):
        sys.exit(f"GitHub returned errors: {data['errors']}")
    return data["data"]["search"]


def pull_requests(state):
    found, after = {}, None
    while True:
        page = graphql({"q": f"author:{AUTHOR} type:pr is:{state} is:public -user:{' -user:'.join(sorted(OWN))}", "after": after})
        found.update({n["url"]: n for n in page["nodes"] if n})
        if not page["pageInfo"]["hasNextPage"]:
            break
        after = page["pageInfo"]["endCursor"]
    if len(found) != page["issueCount"]:
        sys.exit(f"{state}: read {len(found)} of {page['issueCount']}; README.md left as it was")
    return [n for n in found.values() if n["repository"]["nameWithOwner"] not in PAPERWORK and not n["repository"]["isPrivate"]]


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


def section(merged, opened, notes, today):
    m, o = by_project(merged), by_project(opened)
    out = [f"**{count(len(merged), 'pull request')} merged across {count(len(m), 'project')}, and {len(opened)} open across "
           f"{count(len(o), 'project')}.** Most fix a wrong result at its cause; the rest add tests, features or reference "
           f"material a project was missing. <sub>Counts and stars update daily from GitHub, last on {today:%B} {today.day}, {today.year}.</sub>",
           "", "### Merged, by project stars", "", "| Project | Stars | What was wrong, or missing |", "|:--|--:|:--|"]
    for repo, prs in m:
        name = repo["nameWithOwner"]
        lines = []
        for p in prs:
            number = p["number"]
            what = notes["merged"].get(f"{name}#{number}") or plain(p["title"])
            lines.append(f"{what} [#{number}]({p['url']})")
        out.append(f"| **[{notes['names'].get(name, name)}](https://github.com/{name})** | {stars(repo['stargazerCount'])} | {'<br>'.join(lines)} |")
    out += ["", "### Open for review, by project stars", "", *open_rows(o[:TOP_OPEN])]
    if len(o) > TOP_OPEN:
        out += ["", "<details>", f"<summary><strong>The other {count(len(o) - TOP_OPEN, 'project')}</strong></summary>", "", *open_rows(o[TOP_OPEN:]), "", "</details>"]
    return "\n".join(out)


def glance(merged, opened, notes, today):
    """The numbers table near the top. Stars are counted once per project; they are the projects' reach, not mine."""
    m, o = by_project(merged), by_project(opened)
    reach = {r["nameWithOwner"]: r["stargazerCount"] for r, _ in m + o}
    rows = [("Years in revenue operations", notes["years"].replace(" years", "")),
            ("Merged pull requests", f"{len(merged):,} across {count(len(m), 'project')}"),
            ("Open pull requests", f"{len(opened):,} across {count(len(o), 'project')}"),
            ("Stars of projects I've merged into", f"{sum(r['stargazerCount'] for r, _ in m):,}"),
            ("Stars of all projects I've contributed to", f"{sum(reach.values()):,} across {count(len(reach), 'project')}")]
    return "\n".join(["| Measure | Value |", "|:--|--:|", *(f"| {a} | {b} |" for a, b in rows), "",
                      f"<sub>From GitHub's public API, updated daily, last on {today:%B} {today.day}, {today.year}. "
                      "Stars show each project's reach, not personal credit; a project is counted once.</sub>"])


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
    today = today or datetime.datetime.now(datetime.timezone.utc).date()
    text = replace(README.read_text(), (START, END), section(merged, opened, notes, today))
    text = replace(text, GLANCE, glance(merged, opened, notes, today))
    README.write_text(stamp_boxes(text, {"merged": len(merged), "open": len(opened)}))
    draw_counts({"merged": len(merged), "open": len(opened)})
    for pr in missing:
        print(f"no description yet for {key(pr)}: {pr['title']}")
    print(f"{len(merged)} merged, {len(opened)} open")


if __name__ == "__main__":
    main()
