#!/usr/bin/env python3
"""Merge multiple text files into one output file."""
from __future__ import annotations

import argparse
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Merge multiple text files into a single output file."
    )
    parser.add_argument(
        "inputs",
        nargs="+",
        type=Path,
        help="Input text files to merge, in the order they should be combined.",
    )
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        required=True,
        help="Output file path.",
    )
    parser.add_argument(
        "--separator",
        default="",
        help="Optional separator to insert between files (default: none).",
    )
    return parser.parse_args()


def read_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except FileNotFoundError as exc:
        raise SystemExit(f"Input file not found: {path}") from exc
    except UnicodeDecodeError as exc:
        raise SystemExit(
            f"Could not decode {path}. Please ensure it's UTF-8 encoded."
        ) from exc


def main() -> None:
    args = parse_args()
    parts: list[str] = []
    for input_path in args.inputs:
        parts.append(read_text(input_path))
    merged = args.separator.join(parts)
    args.output.write_text(merged, encoding="utf-8")
    print(f"Merged {len(args.inputs)} files into {args.output}")


if __name__ == "__main__":
    main()
