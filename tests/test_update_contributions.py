"""python3 -m unittest discover tests"""
import copy
import datetime
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
FIXTURES = Path(__file__).resolve().parent / "fixtures"
sys.path.insert(0, str(REPO / "tools"))
import update_contributions as u  # noqa: E402

DAY = datetime.date(2026, 12, 22)


def search_from(found):
    """A stand-in for GitHub search, serving the fixture in pages of 100 like the API."""
    def graphql(variables):
        rows = found["merged" if "is:merged" in variables["q"] else "open"]
        start = int(variables["after"] or 0)
        more = start + 100 < len(rows)
        return {"issueCount": len(rows), "pageInfo": {"hasNextPage": more, "endCursor": str(start + 100)},
                "nodes": rows[start:start + 100]}
    return graphql


class Profile(unittest.TestCase):
    def setUp(self):
        self.dir = Path(tempfile.mkdtemp())
        # frozen inputs from 22 Dec 2026, so the tests keep passing as the live README, notes and boxes move on
        shutil.copytree(FIXTURES / "tools", self.dir / "tools")
        (self.dir / "assets").mkdir()
        shutil.copy(FIXTURES / "README-before.md", self.dir / "README.md")
        self.saved = {k: getattr(u, k) for k in ("ROOT", "README", "graphql")}
        u.ROOT, u.README = self.dir, self.dir / "README.md"
        self.found = json.loads((FIXTURES / "search-2026-12-22.json").read_text())
        u.graphql = search_from(self.found)

    def tearDown(self):
        for k, v in self.saved.items():
            setattr(u, k, v)
        shutil.rmtree(self.dir)

    def readme(self):
        return u.README.read_text()

    def test_the_fixture_gives_the_expected_readme_and_boxes(self):
        u.main([], today=DAY)
        self.assertEqual(self.readme(), (FIXTURES / "README-after.md").read_text())
        for box in ("box-merged.svg", "box-merged-mobile.svg", "box-open.svg", "box-open-mobile.svg"):
            self.assertEqual((self.dir / "assets" / box).read_text(), (FIXTURES / "boxes" / box).read_text(), box)

    def test_the_daily_run_refreshes_stars_and_date_without_a_new_pr(self):
        u.main([], today=DAY)
        self.found["merged"][0]["repository"]["stargazerCount"] += 1000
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
        self.assertIn(f"{u.plain(new['title'])} [#{new['number']}]({new['url']})", self.readme())
        self.assertIn("124 pull requests merged", self.readme())

    def test_no_issue_when_every_merge_is_described(self):
        body = self.dir / "issue.md"
        u.main(["--issue-body", str(body)], today=DAY)
        self.assertFalse(body.exists())

    def test_a_short_read_writes_nothing(self):
        def short(variables):
            page = search_from(self.found)(variables)
            page["nodes"] = page["nodes"][:-1] if not page["pageInfo"]["hasNextPage"] else page["nodes"]
            return page
        u.graphql = short
        with self.assertRaises(SystemExit):
            u.main([], today=DAY)
        self.assertEqual(self.readme(), (FIXTURES / "README-before.md").read_text())


if __name__ == "__main__":
    unittest.main()
