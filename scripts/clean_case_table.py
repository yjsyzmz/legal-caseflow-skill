"""Clean case spreadsheets with conservative transformations."""

from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd


def load_table(path: str) -> pd.DataFrame:
    source = Path(path)
    if source.suffix.lower() in {".xlsx", ".xlsm", ".xls"}:
        return pd.read_excel(source)
    return pd.read_csv(source)


def normalize_columns(df: pd.DataFrame) -> pd.DataFrame:
    result = df.copy()
    result.columns = [
        str(column).strip().lower().replace(" ", "_").replace("-", "_")
        for column in result.columns
    ]
    result = result.loc[:, [not str(column).startswith("unnamed") for column in result.columns]]
    return result


def dedupe_cases(df: pd.DataFrame) -> pd.DataFrame:
    subset = [column for column in ["case_id", "case_number", "case_name"] if column in df.columns]
    if subset:
        return df.drop_duplicates(subset=subset, keep="first")
    return df.drop_duplicates(keep="first")


def standardize_dates(df: pd.DataFrame) -> pd.DataFrame:
    result = df.copy()
    for column in result.columns:
        if "date" in column or column.endswith("_at"):
            parsed = pd.to_datetime(result[column], errors="coerce")
            result[column] = parsed.dt.strftime("%Y-%m-%d").where(parsed.notna(), result[column])
    return result


def export_cleaned_table(df: pd.DataFrame, output_path: str) -> None:
    target = Path(output_path)
    if target.suffix.lower() == ".csv":
        df.to_csv(target, index=False)
    else:
        df.to_excel(target, index=False)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("input_path")
    parser.add_argument("output_path")
    args = parser.parse_args()

    df = load_table(args.input_path)
    df = normalize_columns(df)
    df = dedupe_cases(df)
    df = standardize_dates(df)
    export_cleaned_table(df, args.output_path)
    print(f"cleaned_rows={len(df)} output={args.output_path}")


if __name__ == "__main__":
    main()
