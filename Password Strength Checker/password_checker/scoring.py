"""Weighted rule coverage scoring for the Password Strength Checker."""

from .config import STRENGTH_WEIGHTS
from .models import StrengthResult


def calculate_rule_coverage(result: StrengthResult) -> int:
    """Return the weighted rule coverage percentage (0-100) from a StrengthResult.

    This measures how much of the basic weighted rules the password satisfies.
    It is a rule-coverage heuristic, not an actual security assessment.
    """
    if not result.checks:
        return 0
    total_weight = sum(STRENGTH_WEIGHTS.values())
    score = sum(
        STRENGTH_WEIGHTS.get(check.label, 0.0)
        for check in result.checks
        if check.passed
    )
    percent = round(100.0 * score / total_weight)
    return max(0, min(100, percent))
