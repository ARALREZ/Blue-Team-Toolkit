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
    """Complete result of a password strength evaluation."""

    strength: StrengthLevel
    checks: tuple[RuleCheck, ...]
    passed_count: int
    failed_count: int
    suggestions: tuple[str, ...] = ()

    @property
    def is_strong(self) -> bool:
        """Return True when the overall strength is Strong."""
        return self.strength is StrengthLevel.STRONG
