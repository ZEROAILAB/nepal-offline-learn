"""Validate a local bilingual offline learning library."""

import hashlib
import json
import re
from pathlib import Path


ID_PATTERN = re.compile(r"^[a-z0-9][a-z0-9-]{1,63}$")


def validate_library(content_dir):
    """Return validation errors for a lesson library."""
    root = Path(content_dir).resolve()
    manifest_path = root / "manifest.json"
    errors = []

    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except OSError as exc:
        return ["Cannot read manifest: " + str(exc)]
    except json.JSONDecodeError as exc:
        return ["Invalid manifest JSON: " + str(exc)]

    if not isinstance(manifest, dict):
        return ["Manifest must be a JSON object"]

    if manifest.get("schema_version") != "1.0":
        errors.append("Manifest schema_version must be 1.0")

    if not isinstance(manifest.get("library_id"), str):
        errors.append("Manifest library_id is required")

    lessons = manifest.get("lessons")
    if not isinstance(lessons, list) or not lessons:
        return errors + ["Manifest lessons must be a non-empty list"]

    seen_ids = set()
    loaded_lessons = {}

    for index, entry in enumerate(lessons):
        prefix = "Lesson entry " + str(index)

        if not isinstance(entry, dict):
            errors.append(prefix + " must be an object")
            continue

        lesson_id = entry.get("id")
        if not isinstance(lesson_id, str) or not ID_PATTERN.fullmatch(lesson_id):
            errors.append(prefix + " has an invalid lesson ID")
            continue

        if lesson_id in seen_ids:
            errors.append("Duplicate lesson ID: " + lesson_id)
            continue
        seen_ids.add(lesson_id)

        relative_path = entry.get("path")
        if not isinstance(relative_path, str) or not relative_path.strip():
            errors.append(prefix + " has no lesson path")
            continue

        candidate = Path(relative_path)
        if candidate.is_absolute() or ".." in candidate.parts:
            errors.append(prefix + " has an unsafe lesson path")
            continue

        lesson_path = (root / candidate).resolve()
        try:
            lesson_path.relative_to(root)
        except ValueError:
            errors.append(prefix + " has an unsafe lesson path")
            continue

        try:
            raw = lesson_path.read_bytes()
        except OSError:
            errors.append(prefix + " lesson file is missing or unreadable")
            continue

        expected_hash = entry.get("sha256")
        actual_hash = hashlib.sha256(raw).hexdigest()

        if expected_hash != actual_hash:
            errors.append(prefix + " SHA-256 integrity check failed")
            continue

        try:
            lesson = json.loads(raw.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError):
            errors.append(prefix + " contains invalid lesson JSON")
            continue

        if not isinstance(lesson, dict):
            errors.append(prefix + " lesson must be a JSON object")
            continue

        if lesson.get("schema_version") != "1.0":
            errors.append(prefix + " has an unsupported lesson schema")

        if lesson.get("id") != lesson_id:
            errors.append(prefix + " lesson ID does not match manifest")

        for field in ("title", "summary"):
            value = lesson.get(field)
            if not isinstance(value, dict):
                errors.append(prefix + " " + field + " must have en and ne")
            else:
                for language in ("en", "ne"):
                    if not isinstance(value.get(language), str) or not value[language].strip():
                        errors.append(prefix + " " + field + "." + language + " is required")

        if lesson.get("level") not in {"beginner", "intermediate", "advanced"}:
            errors.append(prefix + " has an invalid difficulty level")

        minutes = lesson.get("estimated_minutes")
        if not isinstance(minutes, int) or isinstance(minutes, bool) or minutes <= 0:
            errors.append(prefix + " estimated_minutes must be a positive integer")

        prerequisites = lesson.get("prerequisites")
        if not isinstance(prerequisites, list):
            errors.append(prefix + " prerequisites must be a list")
            prerequisites = []

        sections = lesson.get("sections")
        if not isinstance(sections, list) or not sections:
            errors.append(prefix + " must contain at least one section")
        else:
            for section_index, section in enumerate(sections):
                if not isinstance(section, dict):
                    errors.append(prefix + " section must be an object")
                    continue
                for field in ("heading", "body"):
                    value = section.get(field)
                    if not isinstance(value, dict):
                        errors.append(prefix + " section " + field + " must be bilingual")
                    else:
                        for language in ("en", "ne"):
                            if not isinstance(value.get(language), str) or not value[language].strip():
                                errors.append(prefix + " section " + field + "." + language + " is required")

        loaded_lessons[lesson_id] = lesson

    for lesson_id, lesson in loaded_lessons.items():
        for prerequisite in lesson.get("prerequisites", []):
            if prerequisite not in seen_ids:
                errors.append(
                    "Lesson " + lesson_id + " has unknown prerequisite: "
                    + str(prerequisite)
                )

    return errors
