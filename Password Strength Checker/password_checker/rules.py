"""Basic password rule definitions and checks."""

from .config import MIN_LENGTH, SPECIAL_CHARACTERS
from .models import RuleCheck


def check_password_rules(password: str) -> tuple[RuleCheck, ...]:
    """Run all strength rules against the password and return the raw checks.

    The password is used exactly as provided; it is never stripped or
    normalized.
    """
    password = password or ""
    return (
        RuleCheck("At least 8 characters long", len(password) >= MIN_LENGTH),
        RuleCheck("Contains an uppercase letter", any(c.isupper() for c in password)),
        RuleCheck("Contains a lowercase letter", any(c.islower() for c in password)),
        RuleCheck("Contains a digit", any(c.isdigit() for c in password)),
        RuleCheck(
            "Contains a special character",
            any(c in SPECIAL_CHARACTERS for c in password),
        ),
    )
