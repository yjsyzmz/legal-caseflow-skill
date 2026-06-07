"""Generate case ledgers from extracted JSON records."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

import pandas as pd


LEDGER_COLUMNS = [
    "case_id",
    "case_number",
    "case_name",
    "party_a",
    "party_b",
    "cause_of_action",
    "court",
    "case_stage",
    "claim_amount",
    "key_dates",
    "responsible_lawyer",
    "material_status",
    "missing_materials",
    "next_action",
    "review_required",
    "source_files",
]


def load_records(path: str) -> list[dict[str, Any]]:
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    return data if isinstance(data, list) else [data]


def generate_ledger(records: list[dict[str, Any]]) -> pd.DataFrame:
    rows = []
    for record in records:
        row = {column: record.get(column, "") for column in LEDGER_COLUMNS}
        missing = [column for column in ["case_id", "case_number", "case_name"] if not row[column]]
        row["review_required"] = row["review_required"] or ("需人工复核" if missing else "")
        row["missing_materials"] = row["missing_materials"] or ",".join(missing)
        rows.append(row)
    return pd.DataFrame(rows, columns=LEDGER_COLUMNS)


def export_ledger(df: pd.DataFrame, output_base: str) -> None:
    base = Path(output_base)
    csv_path = base.with_suffix(".csv")
    xlsx_path = base.with_suffix(".xlsx")
    df.to_csv(csv_path, index=False)
    df.to_excel(xlsx_path, index=False)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("records_json")
    parser.add_argument("--output-base", default="case_ledger")
    args = parser.parse_args()

    df = generate_ledger(load_records(args.records_json))
    export_ledger(df, args.output_base)
    print(f"ledger_rows={len(df)} output_base={args.output_base}")


if __name__ == "__main__":
    main()
