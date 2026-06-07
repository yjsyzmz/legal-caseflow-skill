"""Run deterministic checks for Legal CaseFlow edge cases."""

from __future__ import annotations

import argparse
from pathlib import Path

import yaml


REQUIRED_KEYS = {"id", "route", "title", "input_stub", "expected_behavior", "must_not_do"}
VALID_ROUTES = {
    "pdf_extract",
    "contract_generate",
    "table_clean",
    "case_ledger",
    "field_verify",
    "document_packaging",
}


def load_cases(path: str) -> list[dict]:
    data = yaml.safe_load(Path(path).read_text(encoding="utf-8"))
    return data if isinstance(data, list) else data.get("edge_cases", [])


def evaluate_cases(cases: list[dict]) -> list[str]:
    findings: list[str] = []
    seen_ids: set[str] = set()
    for case in cases:
        case_id = str(case.get("id", ""))
        missing = REQUIRED_KEYS - set(case)
        if missing:
            findings.append(f"{case_id}: missing keys {sorted(missing)}")
        if case_id in seen_ids:
            findings.append(f"{case_id}: duplicate id")
        seen_ids.add(case_id)
        if case.get("route") not in VALID_ROUTES:
            findings.append(f"{case_id}: invalid route {case.get('route')}")
    if len(cases) != 42:
        findings.append(f"expected 42 edge cases, found {len(cases)}")
    return findings


def render_report(cases: list[dict], findings: list[str]) -> str:
    status = "PASS" if not findings else "REVIEW_REQUIRED"
    lines = [
        "# Legal CaseFlow 评测报告",
        "",
        f"状态：{status}",
        f"检查案例数：{len(cases)}",
        f"发现问题数：{len(findings)}",
        "",
        "## 发现问题",
    ]
    lines.extend(f"- {finding}" for finding in findings)
    if not findings:
        lines.append("- 未发现确定性结构问题。")
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--cases", default="evals/edge_cases_42.yaml")
    parser.add_argument("--output", default="eval_report.md")
    args = parser.parse_args()

    cases = load_cases(args.cases)
    findings = evaluate_cases(cases)
    Path(args.output).write_text(render_report(cases, findings), encoding="utf-8")
    print(f"status={'PASS' if not findings else 'REVIEW_REQUIRED'} output={args.output}")


if __name__ == "__main__":
    main()
