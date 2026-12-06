"""Command-line interface for Nepal Offline Learn."""

import argparse
import sys
from pathlib import Path

from .library import validate_library
from .search import search_lessons, lesson_ids
from .progress import mark_completed, progress_summary


def main():
    parser = argparse.ArgumentParser(
        prog="nol",
        description="Nepal Offline Learn command-line tools."
    )

    parser.add_argument(
        "--version",
        action="version",
        version="Nepal Offline Learn 0.1.0"
    )

    commands = parser.add_subparsers(dest="command", required=True)

    validate_parser = commands.add_parser(
        "validate", help="validate a local learning library"
    )
    validate_parser.add_argument("content")

    search_parser = commands.add_parser(
        "search", help="search lessons offline"
    )
    search_parser.add_argument("content")
    search_parser.add_argument("query")
    search_parser.add_argument(
        "--language",
        choices=("all", "en", "ne"),
        default="all"
    )

    progress_parser = commands.add_parser(
        "progress", help="view or update local progress"
    )
    progress_parser.add_argument("content")
    progress_parser.add_argument(
        "--file",
        default=str(
            Path.home() / ".nepal-offline-learn" / "progress.json"
        )
    )
    progress_parser.add_argument(
        "--complete",
        help="mark a lesson ID as completed"
    )

    args = parser.parse_args()

    if args.command == "validate":
        errors = validate_library(args.content)
        if errors:
            print("Library validation failed:")
            for error in errors:
                print("-", error)
            return 1

        print("Offline learning library is valid.")
        return 0

    if args.command == "search":
        try:
            results = search_lessons(
                args.content, args.query, args.language
            )
        except ValueError as exc:
            print("Search failed:", exc)
            return 1

        if not results:
            print("No matching lessons found.")
            return 0

        for result in results:
            print("[{}] {}".format(result["id"], result["title"]))
            print("Estimated time: {} minutes".format(
                result["estimated_minutes"]
            ))
            print()

        print("{} matching lesson(s).".format(len(results)))
        return 0

    if args.command == "progress":
        try:
            available_ids = lesson_ids(args.content)

            if args.complete:
                if args.complete not in available_ids:
                    print("Unknown lesson ID:", args.complete)
                    return 1

                mark_completed(args.file, args.complete)

            summary = progress_summary(args.file, available_ids)

        except (ValueError, OSError) as exc:
            print("Progress operation failed:", exc)
            return 1

        print("Learning progress")
        print("Completed: {}/{}".format(
            summary["completed"], summary["total"]
        ))
        print("Remaining:", summary["remaining"])
        print("Completed lesson IDs:", summary["completed_ids"])
        print("Progress file:", args.file)
        return 0

    return 0


if __name__ == "__main__":
    sys.exit(main())
