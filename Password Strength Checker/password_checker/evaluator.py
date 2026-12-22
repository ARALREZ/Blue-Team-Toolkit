"""Password evaluation logic for the Password Strength Checker."""

from .common_passwords import is_common_password
from .config import MIN_LENGTH
from .models import StrengthLevel, StrengthResult
from .rules import check_password_rules

SUGGESTIONS: dict[str, str] = {
    "At least 8 characters long": f"Add at least {MIN_LENGTH} characters.",
    "Contains an uppercase letter": "Add at least one uppercase letter (A-Z).",
    "Contains a lowercase letter": "Add at least one lowercase letter (a-z).",
    "Contains a digit": "Add at least one number (0-9).",
    "Contains a special character": "Add at least one special character (e.g. ! @ # $).",
}


def basic_strength(passed_count: int, total_checks: int) -> StrengthLevel:
    """Classify the password from the number of basic rules it satisfies."""
    if passed_count == total_checks:
        return StrengthLevel.STRONG
    if passed_count >= 3:
        return StrengthLevel.MEDIUM
    return StrengthLevel.WEAK


def evaluate_password(password: str) -> StrengthResult:
    """Evaluate the password against the basic strength rules and the common-password list.

    Returns a StrengthResult with the final strength, per-rule checks,
    improvement suggestions for failed rules, and whether the password
    was found in the local common-password list.

    The final strength reflects basic rule compliance plus common-password
    detection; it is not an actual security assessment.
    """
    checks = check_password_rules(password)
    passed_count = sum(1 for check in checks if check.passed)
    failed_count = len(checks) - passed_count
    is_common = is_common_password(password)

    strength = basic_strength(passed_count, len(checks))
    if is_common:
        strength = StrengthLevel.WEAK

    suggestions = tuple(
        SUGGESTIONS[check.label] for check in checks if not check.passed
    )

    return StrengthResult(
        strength=strength,
        checks=checks,
        passed_count=passed_count,
        failed_count=failed_count,
        suggestions=suggestions,
        is_common=is_common,
    )
