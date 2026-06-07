"""Validate required fields and generate a Chinese missing-field report."""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path
from typing import Any


def load_records(path: str) -> list[dict[str, Any]]:
    source = Path(path)
    if source.suffix.lower() == ".json":
        data = json.loads(source.read_text(encoding="utf-8"))
        return data if isinstance(data, list) else [data]
    with source.open(newline="", encoding="utf-8-sig") as handle:
        return list(csv.DictReader(handle))


def validate_required_fields(records: list[dict[str, Any]], fields: list[str]) -> list[dict[str, str]]:
    missing: list[dict[str, str]] = []
    for index, record in enumerate(records, start=1):
        for field in fields:
            if not str(record.get(field, "")).strip():
                missing.append(
                    {
                        "record": str(index),
                        "field": field,
                        "status": "missing",
                        "source_checked": str(record.get("source_files", "source_location_unavailable")),
                        "impact": "Required field unavailable",
                        "review_suggestion": "需人工复核",
                    }
                )
    return missing


def render_missing_report(rows: list[dict[str, str]]) -> str:
    lines = [
        "# 缺失字段报告",
        "",
        "| 字段 | 状态 | 已检查来源 | 影响 | 复核建议 |",
        "|---|---|---|---|---|",
    ]
    for row in rows:
        lines.append(
            f"| record {row['record']}::{row['field']} | {row['status']} | "
            f"{row['source_checked']} | {row['impact']} | {row['review_suggestion']} |"
        )
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("input_path")
    parser.add_argument("--fields", required=True, help="Comma-separated required fields")
    parser.add_argument("--output", default="missing_fields_report.md")
    args = parser.parse_args()

    records = load_records(args.input_path)
    rows = validate_required_fields(records, [field.strip() for field in args.fields.split(",")])
    Path(args.output).write_text(render_missing_report(rows), encoding="utf-8")
    print(f"missing_count={len(rows)} output={args.output}")


if __name__ == "__main__":
    main()
