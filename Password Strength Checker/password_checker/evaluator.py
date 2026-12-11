"""Password evaluation logic for the Password Strength Checker."""

from .config import MIN_LENGTH
from .models import StrengthLevel, StrengthResult
from .rules import check_password_rules


def evaluate_password(password: str) -> StrengthResult:
    """Evaluate the password against the basic strength rules.

    Returns a StrengthResult with the overall strength, per-rule checks,
    and improvement suggestions for failed rules.

    The strength reflects basic rule compliance only; it is not an
    actual security assessment.
    """
    checks = check_password_rules(password)
    passed_count = sum(1 for check in checks if check.passed)
    failed_count = len(checks) - passed_count

    if passed_count >= len(checks):
        strength = StrengthLevel.STRONG
    elif passed_count >= 3:
        strength = StrengthLevel.MEDIUM
    else:
        strength = StrengthLevel.WEAK

    suggestions = []
    for check in checks:
        if check.passed:
            continue
        if check.label == "At least 8 characters long":
            suggestions.append(f"Add at least {MIN_LENGTH} characters.")
        elif check.label == "Contains an uppercase letter":
            suggestions.append("Add at least one uppercase letter (A-Z).")
        elif check.label == "Contains a lowercase letter":
            suggestions.append("Add at least one lowercase letter (a-z).")
        elif check.label == "Contains a digit":
            suggestions.append("Add at least one number (0-9).")
        elif check.label == "Contains a special character":
            suggestions.append("Add at least one special character (e.g. ! @ # $).")

    return StrengthResult(
        strength=strength,
        checks=checks,
        passed_count=passed_count,
        failed_count=failed_count,
        suggestions=tuple(suggestions),
    )
