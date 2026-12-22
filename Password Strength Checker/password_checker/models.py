"""Data models for the Password Strength Checker."""

from dataclasses import dataclass
from enum import Enum


class StrengthLevel(str, Enum):
    """Overall password strength result."""

    WEAK = "Weak"
    MEDIUM = "Medium"
    STRONG = "Strong"


@dataclass(frozen=True)
class RuleCheck:
    """Outcome of a single password rule check."""

    label: str
    passed: bool


@dataclass(frozen=True)
class StrengthResult:
    """Complete result of a password strength evaluation.

    `strength` holds the final assessment and also takes the local
    common-password list into account. `checks` only reflect the basic
    password rules.
    """

    strength: StrengthLevel
    checks: tuple[RuleCheck, ...]
    passed_count: int
    failed_count: int
    suggestions: tuple[str, ...] = ()
    is_common: bool = False
