import tempfile
import unittest
from datetime import date
from pathlib import Path
from unittest.mock import Mock

from scripts.refresh import refresh, render

DAY = date(2026, 11, 23)
EMPTY = {"hitCount": 0, "resultList": {"result": []}}


class DeskTests(unittest.TestCase):
    def test_two_schedules_retry_then_skip(self):
        with tempfile.TemporaryDirectory() as folder:
            desk = Path(folder) / "desk.md"
            fetch = Mock(side_effect=[TimeoutError(), EMPTY])
            refresh(desk, fetch, lambda _: None, DAY)
            refresh(desk, fetch, lambda _: None, DAY)
            self.assertEqual(fetch.call_count, 2)
            self.assertIn("No papers matched", desk.read_text())

    def test_incomplete_response_preserves_edition(self):
        with tempfile.TemporaryDirectory() as folder:
            desk = Path(folder) / "desk.md"
            desk.write_text("earlier edition")
            fetch = Mock(return_value={"hitCount": 1, "resultList": {"result": []}})
            with self.assertRaises(ValueError):
                refresh(desk, fetch, lambda _: None, DAY)
            self.assertEqual(desk.read_text(), "earlier edition")

    def test_render_article(self):
        row = dict(source="MED", id="123", title="A [model]", pubYear="2026")
        page = render({"hitCount": 1, "resultList": {"result": [row]}}, DAY)
        self.assertIn(r"A \[model\]", page)
        self.assertIn("https://europepmc.org/article/MED/123", page)
