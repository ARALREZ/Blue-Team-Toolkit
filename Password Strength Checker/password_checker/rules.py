"""Basic password rule definitions and checks."""

from collections.abc import Callable

from .config import MIN_LENGTH, SPECIAL_CHARACTERS
from .models import RuleCheck

PASSWORD_RULES: tuple[tuple[str, Callable[[str], bool]], ...] = (
    ("At least 8 characters long", lambda pwd: len(pwd) >= MIN_LENGTH),
    ("Contains an uppercase letter", lambda pwd: any(c.isupper() for c in pwd)),
    ("Contains a lowercase letter", lambda pwd: any(c.islower() for c in pwd)),
    ("Contains a digit", lambda pwd: any(c.isdigit() for c in pwd)),
    (
        "Contains a special character",
        lambda pwd: any(c in SPECIAL_CHARACTERS for c in pwd),
    ),
)


def check_password_rules(password: str) -> tuple[RuleCheck, ...]:
    """Run all strength rules against the password and return the raw checks.

    The password is used exactly as provided; it is never stripped or
    normalized.
    """
    password = password or ""
    return tuple(
        RuleCheck(label=label, passed=bool(rule(password)))
        for label, rule in PASSWORD_RULES
    )
