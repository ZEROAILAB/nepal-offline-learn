"""Local-only learner progress storage."""

import json
from datetime import datetime, timezone
from pathlib import Path


def load_progress(progress_file):
    """Load progress from a local JSON file."""
    path = Path(progress_file)

    if not path.exists():
        return {
            "schema_version": "1.0",
            "completed_lessons": {},
        }

    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError("Cannot read progress file: " + str(exc))

    if not isinstance(data, dict):
        raise ValueError("Progress file must be a JSON object")

    if data.get("schema_version") != "1.0":
        raise ValueError("Unsupported progress schema version")

    completed = data.get("completed_lessons")
    if not isinstance(completed, dict):
        raise ValueError("completed_lessons must be an object")

    for lesson_id, timestamp in completed.items():
        if not isinstance(lesson_id, str) or not isinstance(timestamp, str):
            raise ValueError("Progress entries must contain text IDs and timestamps")

    return data


def mark_completed(progress_file, lesson_id):
    """Mark a lesson complete and atomically save local progress."""
    if not isinstance(lesson_id, str) or not lesson_id.strip():
        raise ValueError("Lesson ID must not be empty")

    data = load_progress(progress_file)
    data["completed_lessons"][lesson_id] = (
        datetime.now(timezone.utc).isoformat()
    )

    path = Path(progress_file)
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + ".tmp")

    try:
        temporary.write_text(
            json.dumps(data, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        temporary.replace(path)
    finally:
        if temporary.exists():
            temporary.unlink()

    return data


def progress_summary(progress_file, available_lesson_ids):
    """Summarize completed and remaining lessons in this library."""
    data = load_progress(progress_file)
    available = set(available_lesson_ids)
    completed = set(data["completed_lessons"]).intersection(available)

    return {
        "total": len(available),
        "completed": len(completed),
        "remaining": len(available) - len(completed),
        "completed_ids": sorted(completed),
    }
