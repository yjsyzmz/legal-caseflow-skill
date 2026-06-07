"""Extract text and tables from legal PDFs.

This script is deterministic and does not perform OCR. It reports when OCR is
likely needed so a human can decide the next step.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


def extract_text(pdf_path: str) -> dict[str, Any]:
    warnings: list[str] = []
    path = Path(pdf_path)
    result: dict[str, Any] = {
        "file": str(path),
        "page_count": 0,
        "text_by_page": [],
        "tables": [],
        "scanned_likely": False,
        "warnings": warnings,
    }

    try:
        from pypdf import PdfReader
    except ImportError:
        warnings.append("pypdf_not_installed")
        return result

    try:
        reader = PdfReader(str(path))
        if getattr(reader, "is_encrypted", False):
            warnings.append("pdf_encrypted")
            return result
        result["page_count"] = len(reader.pages)
        for index, page in enumerate(reader.pages, start=1):
            text = page.extract_text() or ""
            result["text_by_page"].append({"page": index, "text": text})
    except Exception as exc:  # pragma: no cover - depends on file corruption
        warnings.append(f"pdf_read_error:{exc}")
        return result

    result["tables"] = extract_tables(pdf_path)
    result["scanned_likely"] = detect_scanned_pdf(pdf_path)
    return result


def extract_tables(pdf_path: str) -> list[dict[str, Any]]:
    try:
        import pdfplumber
    except ImportError:
        return []

    tables: list[dict[str, Any]] = []
    try:
        with pdfplumber.open(pdf_path) as pdf:
            for page_index, page in enumerate(pdf.pages, start=1):
                for table_index, table in enumerate(page.extract_tables() or [], start=1):
                    tables.append(
                        {
                            "page": page_index,
                            "table_index": table_index,
                            "rows": table,
                        }
                    )
    except Exception:
        return tables
    return tables


def detect_scanned_pdf(pdf_path: str) -> bool:
    data = extract_text_without_tables(pdf_path)
    if not data["page_count"]:
        return False
    non_empty_pages = sum(1 for item in data["text_by_page"] if item["text"].strip())
    return non_empty_pages == 0


def extract_text_without_tables(pdf_path: str) -> dict[str, Any]:
    try:
        from pypdf import PdfReader
    except ImportError:
        return {"page_count": 0, "text_by_page": []}

    reader = PdfReader(pdf_path)
    if getattr(reader, "is_encrypted", False):
        return {"page_count": len(reader.pages), "text_by_page": []}
    return {
        "page_count": len(reader.pages),
        "text_by_page": [
            {"page": index, "text": page.extract_text() or ""}
            for index, page in enumerate(reader.pages, start=1)
        ],
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("pdf_path")
    parser.add_argument("--output")
    args = parser.parse_args()

    result = extract_text(args.pdf_path)
    payload = json.dumps(result, ensure_ascii=False, indent=2)
    if args.output:
        Path(args.output).write_text(payload, encoding="utf-8")
    else:
        print(payload)


if __name__ == "__main__":
    main()
