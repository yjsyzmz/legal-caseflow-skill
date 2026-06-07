"""Normalize party names and emit candidate mappings for review."""

from __future__ import annotations

import argparse
import json
import re
import unicodedata
from pathlib import Path


def normalize_name(name: str) -> str:
    value = unicodedata.normalize("NFKC", str(name)).strip()
    value = re.sub(r"\s+", "", value)
    value = re.sub(r"(有限公司)\s+", r"\1", value)
    value = re.sub(r"\s+(有限公司)", r"\1", value)
    return value


def build_candidate_mapping(names: list[str]) -> dict[str, str]:
    return {name: normalize_name(name) for name in names if name != normalize_name(name)}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("names", nargs="*")
    parser.add_argument("--input")
    parser.add_argument("--output")
    args = parser.parse_args()

    names = args.names
    if args.input:
        names.extend(
            line.strip()
            for line in Path(args.input).read_text(encoding="utf-8").splitlines()
            if line.strip()
        )
    mapping = build_candidate_mapping(names)
    payload = json.dumps(mapping, ensure_ascii=False, indent=2)
    if args.output:
        Path(args.output).write_text(payload, encoding="utf-8")
    else:
        print(payload)


if __name__ == "__main__":
    main()
