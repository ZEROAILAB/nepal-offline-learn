import io
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from nepal_offline_learn.cli import main


ROOT = Path(__file__).resolve().parents[1]
CONTENT = str(ROOT / "content")


class TestCLI(unittest.TestCase):
    def run_cli(self, arguments):
        output = io.StringIO()
        with patch("sys.argv", ["nol"] + arguments):
            with redirect_stdout(output):
                result = main()
        return result, output.getvalue()

    def test_validate_command(self):
        result, output = self.run_cli(["validate", CONTENT])
        self.assertEqual(result, 0)
        self.assertIn("is valid", output)

    def test_english_search_command(self):
        result, output = self.run_cli([
            "search", CONTENT, "Python", "--language", "en"
        ])
        self.assertEqual(result, 0)
        self.assertIn("python-intro", output)

    def test_complete_lesson_command(self):
        with tempfile.TemporaryDirectory() as directory:
            progress_file = str(Path(directory) / "progress.json")
            result, output = self.run_cli([
                "progress", CONTENT,
                "--file", progress_file,
                "--complete", "python-intro",
            ])
            self.assertEqual(result, 0)
            self.assertIn("Completed: 1/3", output)

    def test_unknown_lesson_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            result, output = self.run_cli([
                "progress", CONTENT,
                "--file", str(Path(directory) / "progress.json"),
                "--complete", "not-a-real-lesson",
            ])
            self.assertEqual(result, 1)
            self.assertIn("Unknown lesson ID", output)


if __name__ == "__main__":
    unittest.main()
