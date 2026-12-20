"""Summarize validator diagnostics and changed lines for the case report."""
import difflib
from dataclasses import dataclass
from typing import Dict, List, Optional

from agree_autogen.metrics.error_taxonomy import classify_error


@dataclass
class ErrorClassification:
    """Counts for the T1-T5 error taxonomy."""

    T1: int = 0  # Lexical and basic syntax
    T2: int = 0  # External references and context
    T3: int = 0  # Architecture and component-structure violations
    T4: int = 0  # Declarations and identifier conflicts
    T5: int = 0  # Type and numeric-logic issues

    def to_dict(self) -> Dict[str, int]:
        return {"T1": self.T1, "T2": self.T2, "T3": self.T3, "T4": self.T4, "T5": self.T5}

    def has_any_error(self) -> bool:
        return any(value > 0 for value in self.to_dict().values())


class ErrorClassifier:
    """Rule-based classifier for validation diagnostics."""

    @classmethod
    def classify_errors(cls, errors: List[str], aadl_code: Optional[str] = None) -> ErrorClassification:
        result = ErrorClassification()
        for error in errors:
            for category in classify_error(error):
                setattr(result, category, getattr(result, category) + 1)
        return result


class CodeChangeAnalyzer:
    """Analyze line-level changes between first-pass and final code."""

    @classmethod
    def count_changed_lines(cls, original_code: str, fixed_code: str) -> int:
        if not original_code and not fixed_code:
            return 0
        original_lines = original_code.splitlines()
        fixed_lines = fixed_code.splitlines()
        matcher = difflib.SequenceMatcher(None, original_lines, fixed_lines)
        changed = 0
        for tag, i1, i2, j1, j2 in matcher.get_opcodes():
            if tag == "equal":
                continue
            changed += max(i2 - i1, j2 - j1)
        return changed
