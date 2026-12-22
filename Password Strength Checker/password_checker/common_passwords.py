"""Small built-in list of commonly used passwords.

The list is intentionally short and local. It is illustrative only and
does not claim to detect every weak or compromised password.
"""

COMMON_PASSWORDS: tuple[str, ...] = (
    "password",
    "password1!",
    "12345678",
    "qwerty123",
    "admin123",
    "letmein",
    "welcome1",
)

COMMON_PASSWORD_WARNING = (
    "Warning: This password is a commonly used password and can be "
    "guessed easily. Please choose a more unique password."
)


def is_common_password(password: str) -> bool:
    """Return True when the password matches a known common password.

    The comparison is case-insensitive. The entered password is used
    only for this in-memory comparison and is never stored or logged.
    """
    lowered = (password or "").lower()
    return any(lowered == common for common in COMMON_PASSWORDS)
