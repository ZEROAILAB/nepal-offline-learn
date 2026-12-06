"""Local search for bilingual lesson content."""

import json
import unicodedata
from pathlib import Path

from .library import validate_library


def load_lessons(content_dir):
    """Load lessons only after the library passes validation."""
    root = Path(content_dir).resolve()
    errors = validate_library(root)

    if errors:
        raise ValueError("; ".join(errors))

    manifest = json.loads(
        (root / "manifest.json").read_text(encoding="utf-8")
    )

    lessons = {}
    for entry in manifest["lessons"]:
        path = root / entry["path"]
        lesson = json.loads(path.read_text(encoding="utf-8"))
        lessons[lesson["id"]] = lesson

    return lessons


def lesson_ids(content_dir):
    """Return the IDs of all validated lessons."""
    return sorted(load_lessons(content_dir))


def search_lessons(content_dir, query, language="all"):
    """Search lesson titles, summaries and sections locally."""
    if not isinstance(query, str) or not query.strip():
        raise ValueError("Search query must not be empty")

    if language not in {"all", "en", "ne"}:
        raise ValueError("Language must be all, en or ne")

    lessons = load_lessons(content_dir)
    needle = unicodedata.normalize("NFC", query).casefold()
    results = []

    for lesson_id, lesson in lessons.items():
        languages = ("en", "ne") if language == "all" else (language,)
        searchable = []

        for field in ("title", "summary"):
            values = lesson.get(field, {})
            for lang in languages:
                searchable.append(values.get(lang, ""))

        for section in lesson.get("sections", []):
            for field in ("heading", "body"):
                values = section.get(field, {})
                for lang in languages:
                    searchable.append(values.get(lang, ""))

        text = unicodedata.normalize(
            "NFC", " ".join(searchable)
        ).casefold()

        if needle in text:
            title = lesson.get("title", {})
            results.append({
                "id": lesson_id,
                "title": title.get(language if language != "all" else "en", lesson_id),
                "estimated_minutes": lesson.get("estimated_minutes", 0),
            })

    return sorted(results, key=lambda item: item["id"])
