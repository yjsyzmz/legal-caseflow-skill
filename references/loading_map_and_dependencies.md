# 加载地图与依赖

## 路线加载

- `pdf_extract`：`checklist_pdf_extraction.md`、`protocols/evidence_protocol.md`、`scripts/extract_pdf_text.py`。
- `contract_generate`：`checklist_contract_generation.md`、`protocols/legal_boundary.md`、`templates/contract_draft_template.md`。
- `table_clean`：`checklist_table_cleaning.md`、`scripts/clean_case_table.py`、`scripts/normalize_party_names.py`。
- `case_ledger`：`checklist_case_ledger.md`、`templates/case_ledger_schema.md`、`scripts/generate_case_ledger.py`。
- `field_verify`：`protocols/evidence_protocol.md`、`protocols/version_priority.md`、`templates/review_memo_template.md`。
- `document_packaging`：`checklist_document_packaging.md`、`templates/missing_fields_report.md`。

## Python 依赖

- 常用依赖：`pandas`、`openpyxl`、`pypdf`、`pyyaml`。
- 可选依赖：`pdfplumber`、`dspy`。
- 确定性脚本不需要 API Key。
