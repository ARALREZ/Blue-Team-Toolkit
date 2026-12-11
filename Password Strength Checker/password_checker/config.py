"""Central configuration for the Password Strength Checker."""

import string

MIN_LENGTH = 8
SPECIAL_CHARACTERS = frozenset(string.punctuation)

STRENGTH_WEIGHTS: dict[str, float] = {
    "At least 8 characters long": 30.0,
    "Contains an uppercase letter": 10.0,
    "Contains a lowercase letter": 10.0,
    "Contains a digit": 15.0,
    "Contains a special character": 10.0,
}
