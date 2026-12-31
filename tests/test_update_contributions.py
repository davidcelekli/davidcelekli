"""python3 -m unittest discover tests"""
import copy
import datetime
import json
import re
import shutil
import sys
import tempfile
import unittest
import urllib.parse
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
FIXTURES = Path(__file__).resolve().parent / "fixtures"
sys.path.insert(0, str(REPO / "tools"))
import update_contributions as u  # noqa: E402

DAY = datetime.date(2026, 12, 22)


def search_from(found, short=False):
    """Stand-ins for GitHub: REST search over the fixture in pages of 100, and GraphQL repository lookups."""
    def rest(path):
        query = urllib.parse.parse_qs(urllib.parse.urlsplit(path).query)
        rows = found["merged" if "is:merged" in query["q"][0] else "open"]
        page = int(query["page"][0])
        items = [{"number": n["number"], "title": n["title"], "html_url": n["url"],
                  "repository_url": f"https://api.github.com/repos/{n['repository']['nameWithOwner']}"}
                 for n in rows[(page - 1) * 100:page * 100]]
        if short and page * 100 >= len(rows):
            items = items[:-1]
        return {"total_count": len(rows), "incomplete_results": False, "items": items}

    def graphql(query):
        repos = {n["repository"]["nameWithOwner"]: n["repository"] for rows in found.values() for n in rows}
        return {alias: repos[f"{owner}/{name}"] for alias, owner, name in
                re.findall(r'(r\d+): repository\(owner: "([^"]+)", name: "([^"]+)"\)', query)}
    return rest, graphql


class Profile(unittest.TestCase):
    def setUp(self):
        self.dir = Path(tempfile.mkdtemp())
        # frozen inputs from 22 Dec 2026, so the tests keep passing as the live README, notes and boxes move on
        shutil.copytree(FIXTURES / "tools", self.dir / "tools")
        (self.dir / "assets").mkdir()
        shutil.copy(FIXTURES / "README-before.md", self.dir / "README.md")
        self.saved = {k: getattr(u, k) for k in ("ROOT", "README", "CONTRIBUTIONS", "STATS", "rest", "graphql", "record")}
        u.ROOT, u.README, u.CONTRIBUTIONS, u.STATS = self.dir, self.dir / "README.md", self.dir / "CONTRIBUTIONS.md", self.dir / "stats.json"
        self.found = json.loads((FIXTURES / "search-2026-12-22.json").read_text())
        u.rest, u.graphql = search_from(self.found)
        # github.io's record: three merged (2, 10 and 30 hours to merge) and one closed unmerged
        u.record = lambda: {"merged": [{"pr": f"a/b#{n}", "created": "2026-12-20T00:00:00Z", "merged": f"2026-12-{20 + h // 24:02d}T{h % 24:02d}:00:00Z"}
                                       for n, h in ((1, 2), (2, 10), (3, 30))],
                            "open": [], "closed": [{"pr": "a/b#4", "created": "2026-12-20T00:00:00Z", "closed": "2026-12-21T00:00:00Z"}]}
        u._repos.clear()

    def tearDown(self):
        for k, v in self.saved.items():
            setattr(u, k, v)
        shutil.rmtree(self.dir)

    def readme(self):
        return u.README.read_text()

    def full_list(self):
        return u.CONTRIBUTIONS.read_text()

    def test_the_fixture_gives_the_expected_readme_and_boxes(self):
        u.main([], today=DAY)
        self.assertEqual(self.readme(), (FIXTURES / "README-after.md").read_text())
        self.assertEqual(self.full_list(), (FIXTURES / "CONTRIBUTIONS-after.md").read_text())
        for box in ("box-merged.svg", "box-merged-mobile.svg", "box-open.svg", "box-open-mobile.svg"):
            self.assertEqual((self.dir / "assets" / box).read_text(), (FIXTURES / "boxes" / box).read_text(), box)

    def test_the_record_table_shows_counts_pace_and_star_reach_but_no_rank(self):
        u.main([], today=DAY)
        table = self.readme().split(u.GLANCE[0])[1].split(u.GLANCE[1])[0]
        rows = [line for line in table.splitlines() if line.startswith("<tr>")]
        self.assertEqual([re.search(r"<td>([^<]+)</td>", r)[1] for r in rows[1:]],
                         ["Merged pull requests", "Decided pull requests merged", "Median time to merge", "Open pull requests",
                          "Star reach, projects with a merged pull request", "Star reach, all projects contributed to"])
        self.assertNotIn("gitranks", table)

    def test_the_star_reach_rows_match_stats_json(self):
        u.main([], today=DAY)
        got = json.loads((self.dir / "stats.json").read_text())
        table = self.readme().split(u.GLANCE[0])[1].split(u.GLANCE[1])[0]
        self.assertIn(f'<td>Star reach, projects with a merged pull request</td><td align="right">{u.reach(got["starsMerged"])} stars across {u.count(got["mergedProjects"], "project")}</td>', table)
        self.assertIn(f'<td>Star reach, all projects contributed to</td><td align="right">{u.reach(got["starsAll"])} stars across {u.count(got["projectsAll"], "project")}</td>', table)

    def test_star_totals_are_short(self):
        self.assertEqual([u.reach(n) for n in (950, 4200, 1083564, 2747028)], ["950", "4.2k", "1.08M", "2.75M"])

    def test_the_glance_table_shows_the_merge_rate_and_median_time_to_merge(self):
        u.main([], today=DAY)
        self.assertIn('<tr><td>Decided pull requests merged</td><td align="right">75% (3 of 4; 95% CI 30.1\u201395.4%)</td></tr>', self.readme())
        self.assertIn('<tr><td>Median time to merge</td><td align="right">10.0 hours</td></tr>', self.readme())
        self.assertIn("merge rate and time from the record on davidcelekli.github.io", self.readme())

    def test_the_interval_matches_a_known_wilson_value(self):
        self.assertEqual(u.with_interval("96% (521 of 543)"), "96% (521 of 543; 95% CI 93.9\u201397.3%)")
        self.assertEqual(u.with_interval("no counts"), "no counts")

    def test_without_the_record_the_glance_table_leaves_out_the_two_rows(self):
        u.record = lambda: None
        u.main([], today=DAY)
        self.assertNotIn("Median time to merge", self.readme())
        self.assertNotIn("merge rate and time", self.readme())

    def test_the_daily_run_refreshes_stars_and_date_without_a_new_pr(self):
        u.main([], today=DAY)
        self.found["merged"][0]["repository"]["stargazerCount"] += 1000
        u._repos.clear()
        u.main([], today=DAY + datetime.timedelta(days=1))
        self.assertIn("last on December 23, 2026", self.readme())

    def test_a_new_merge_without_a_description_shows_its_title_and_asks_for_one(self):
        u.main([], today=DAY)
        new = copy.deepcopy(self.found["open"][0])
        self.found["open"] = self.found["open"][1:]
        self.found["merged"].append(new)
        body = self.dir / "issue.md"
        u.main(["--issue-body", str(body)], today=DAY)
        name = new["repository"]["nameWithOwner"]
        self.assertIn(f"[{name}#{new['number']}]({new['url']}) {new['title']}", body.read_text())
        self.assertIn(f"{u.plain(new['title'])} [#{new['number']}]({new['url']})", self.full_list())
        self.assertRegex(self.readme(), r"Merged pull requests</td><td[^>]*>124 across")
        self.assertIn("124 pull requests merged", self.full_list())

    def test_the_readme_block_links_to_the_full_lists_without_repeating_the_counts(self):
        u.main([], today=DAY)
        block = self.readme().split(u.START)[1].split(u.END)[0]
        self.assertNotIn("pull requests merged", block)  # the record table above already gives them
        self.assertIn("](CONTRIBUTIONS.md)", block)
        self.assertIn("](CONTRIBUTIONS.md#open-for-review)", block)
        self.assertNotIn("<details>", block)  # the full lists live in CONTRIBUTIONS.md, not on the profile

    def test_contributions_md_shows_every_merged_project_by_stars_with_each_fix_and_every_open_project(self):
        u.main([], today=DAY)
        page = self.full_list()
        notes = json.loads((self.dir / "tools" / "contributions.json").read_text())
        rows = u.by_project([dict(n) for n in self.found["merged"]])
        for line in u.merged_rows(rows, notes):
            self.assertIn(line, page)
        for repo, _ in u.by_project([dict(n) for n in self.found["open"]]):
            self.assertIn(f"[{repo['nameWithOwner']}](https://github.com/{repo['nameWithOwner']})", page.split("## Open for review")[1])

    def test_stats_json_gives_the_same_counts_and_star_reach_as_the_readme(self):
        u.main([], today=DAY)
        stats = json.loads((self.dir / "stats.json").read_text())
        m = u.by_project([dict(n) for n in self.found["merged"]])
        o = u.by_project([dict(n) for n in self.found["open"]])
        reach = {r["nameWithOwner"]: r["stargazerCount"] for r, _ in m + o}
        self.assertEqual(stats, {"merged": len(self.found["merged"]), "mergedProjects": len(m),
                                 "open": len(self.found["open"]), "openProjects": len(o),
                                 "starsMerged": sum(r["stargazerCount"] for r, _ in m),
                                 "starsAll": sum(reach.values()), "projectsAll": len(reach), "updated": "2026-12-22"})

    def test_no_issue_when_every_merge_is_described(self):
        body = self.dir / "issue.md"
        u.main(["--issue-body", str(body)], today=DAY)
        self.assertFalse(body.exists())

    def test_a_short_read_writes_nothing(self):
        u.rest, u.graphql = search_from(self.found, short=True)
        with self.assertRaises(SystemExit):
            u.main([], today=DAY)
        self.assertEqual(self.readme(), (FIXTURES / "README-before.md").read_text())
        self.assertFalse(u.CONTRIBUTIONS.exists())
        self.assertFalse((self.dir / "stats.json").exists())

if __name__ == "__main__":
    unittest.main()
