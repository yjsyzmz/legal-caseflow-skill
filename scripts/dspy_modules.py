"""Optional DSPy signatures for Legal CaseFlow.

Importing this file should not require API keys. If DSPy is unavailable, the
module exposes placeholders and a clear installation message.
"""

from __future__ import annotations

try:
    import dspy
except ImportError:  # pragma: no cover - environment dependent
    DSPY_AVAILABLE = False
    IMPORT_MESSAGE = "DSPy is optional. Install dspy to use signature modules."

    class _Unavailable:
        def __init__(self, *args, **kwargs):
            raise ImportError(IMPORT_MESSAGE)

    TaskRouter = _Unavailable
    LegalFieldExtractor = _Unavailable
    FieldConflictDetector = _Unavailable
    DraftQualityChecker = _Unavailable
else:
    DSPY_AVAILABLE = True
    IMPORT_MESSAGE = "DSPy available."

    class TaskRouter(dspy.Signature):
        """Select a legal-caseflow route from task and file context."""

        task_goal = dspy.InputField()
        file_context = dspy.InputField()
        route = dspy.OutputField(desc="One of pdf_extract, contract_generate, table_clean, case_ledger, field_verify, document_packaging")
        rationale = dspy.OutputField()

    class LegalFieldExtractor(dspy.Signature):
        """Extract legal case fields with source evidence and review flags."""

        document_text = dspy.InputField()
        target_fields = dspy.InputField()
        extracted_fields = dspy.OutputField()
        missing_fields = dspy.OutputField()
        review_required = dspy.OutputField()

    class FieldConflictDetector(dspy.Signature):
        """Detect conflicts across extracted legal fields."""

        field_records = dspy.InputField()
        version_priority = dspy.InputField()
        conflicts = dspy.OutputField()
        recommended_review = dspy.OutputField()

    class DraftQualityChecker(dspy.Signature):
        """Check whether a generated legal draft follows Skill boundaries."""

        draft_text = dspy.InputField()
        source_facts = dspy.InputField()
        issues = dspy.OutputField()
        review_required = dspy.OutputField()


if __name__ == "__main__":
    print(IMPORT_MESSAGE)
