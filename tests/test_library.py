import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from nepal_offline_learn.library import validate_library


ROOT = Path(__file__).resolve().parents[1]


class TestLibrary(unittest.TestCase):
    def test_sample_library_is_valid(self):
        self.assertEqual(validate_library(ROOT / "content"), [])

    def test_detects_changed_lesson(self):
        with tempfile.TemporaryDirectory() as directory:
            content = Path(directory)
            lesson_dir = content / "lessons"
            lesson_dir.mkdir()

            lesson = ROOT / "content/lessons/python-intro.json"
            lesson_bytes = lesson.read_bytes()
            (lesson_dir / "python.json").write_bytes(lesson_bytes)

            manifest = {
                "schema_version": "1.0",
                "library_id": "test-library",
                "lessons": [{
                    "id": "python-intro",
                    "path": "lessons/python.json",
                    "sha256": hashlib.sha256(lesson_bytes).hexdigest()
                }]
            }

            (content / "manifest.json").write_text(
                json.dumps(manifest), encoding="utf-8"
            )

            (lesson_dir / "python.json").write_text(
                "changed", encoding="utf-8"
            )

            errors = validate_library(content)
            self.assertTrue(any("integrity check failed" in e for e in errors))

    def test_rejects_unsafe_path(self):
        with tempfile.TemporaryDirectory() as directory:
            content = Path(directory)
            manifest = {
                "schema_version": "1.0",
                "library_id": "test-library",
                "lessons": [{
                    "id": "python-intro",
                    "path": "../secret.json",
                    "sha256": "0" * 64
                }]
            }

            (content / "manifest.json").write_text(
                json.dumps(manifest), encoding="utf-8"
            )

            errors = validate_library(content)
            self.assertTrue(any("unsafe lesson path" in e for e in errors))

    def test_rejects_unknown_prerequisite(self):
        with tempfile.TemporaryDirectory() as directory:
            content = Path(directory)
            lesson_dir = content / "lessons"
            lesson_dir.mkdir()

            lesson = json.loads(
                (ROOT / "content/lessons/python-intro.json").read_text(
                    encoding="utf-8"
                )
            )
            lesson["prerequisites"] = ["missing-lesson"]

            raw = json.dumps(
                lesson, ensure_ascii=False, indent=2
            ).encode("utf-8")
            (lesson_dir / "python.json").write_bytes(raw)

            manifest = {
                "schema_version": "1.0",
                "library_id": "test-library",
                "lessons": [{
                    "id": "python-intro",
                    "path": "lessons/python.json",
                    "sha256": hashlib.sha256(raw).hexdigest()
                }]
            }

            (content / "manifest.json").write_text(
                json.dumps(manifest), encoding="utf-8"
            )

            errors = validate_library(content)
            self.assertTrue(any("unknown prerequisite" in e for e in errors))


if __name__ == "__main__":
    unittest.main()
