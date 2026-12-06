import tempfile
import unittest
from pathlib import Path

from nepal_offline_learn.search import search_lessons, lesson_ids
from nepal_offline_learn.progress import (
    load_progress,
    mark_completed,
    progress_summary,
)


ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "content"


class TestOfflineSearch(unittest.TestCase):
    def test_lists_all_lessons(self):
        self.assertEqual(
            lesson_ids(CONTENT),
            ["git-intro", "nepali-unicode", "python-intro"],
        )

    def test_searches_english(self):
        results = search_lessons(CONTENT, "version-control", "en")
        self.assertEqual(
            [item["id"] for item in results],
            ["git-intro"],
        )

    def test_searches_nepali(self):
        results = search_lessons(CONTENT, "नेपाली", "ne")
        self.assertIn(
            "nepali-unicode",
            [item["id"] for item in results],
        )

    def test_rejects_empty_query(self):
        with self.assertRaises(ValueError):
            search_lessons(CONTENT, "   ")


class TestLocalProgress(unittest.TestCase):
    def test_marks_lesson_completed(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "progress.json"
            mark_completed(path, "python-intro")
            data = load_progress(path)
            self.assertIn("python-intro", data["completed_lessons"])

    def test_progress_summary(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "progress.json"
            mark_completed(path, "python-intro")
            summary = progress_summary(
                path,
                ["python-intro", "git-intro", "nepali-unicode"],
            )
            self.assertEqual(summary["completed"], 1)
            self.assertEqual(summary["remaining"], 2)

    def test_unknown_ids_do_not_count(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "progress.json"
            mark_completed(path, "unknown-lesson")
            summary = progress_summary(path, ["python-intro"])
            self.assertEqual(summary["completed"], 0)


if __name__ == "__main__":
    unittest.main()
