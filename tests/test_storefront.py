from html.parser import HTMLParser
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


class StorefrontParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.main_count = 0
        self.footer_count = 0
        self.meta_descriptions = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "main":
            self.main_count += 1
        if tag == "footer":
            self.footer_count += 1
        if tag == "a":
            self.links.append(attrs)
        if tag == "meta" and attrs.get("name") == "description":
            self.meta_descriptions.append(attrs.get("content"))


class StorefrontTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = (ROOT / "index.html").read_text(encoding="utf-8")
        cls.parser = StorefrontParser()
        cls.parser.feed(cls.html)

    def test_page_has_one_main_landmark_and_footer(self):
        self.assertEqual(self.parser.main_count, 1)
        self.assertEqual(self.parser.footer_count, 1)

    def test_page_has_search_description(self):
        self.assertTrue(self.parser.meta_descriptions)
        self.assertIn("SecDevOps", self.parser.meta_descriptions[0])

    def test_external_purchase_link_is_safe(self):
        gumroad_links = [
            link for link in self.parser.links
            if link.get("href", "").startswith("https://dartangyn.gumroad.com/")
        ]
        self.assertEqual(len(gumroad_links), 1)
        tokens = set(gumroad_links[0].get("rel", "").split())
        self.assertIn("noopener", tokens)
        self.assertIn("noreferrer", tokens)

    def test_governance_scope_is_not_overstated(self):
        self.assertIn("not a guarantee", self.html)
        self.assertIn("TopstepX/ProjectX", self.html)


if __name__ == "__main__":
    unittest.main()
