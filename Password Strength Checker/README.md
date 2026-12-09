# Password Strength Checker

A small desktop application built with Python and Tkinter that checks the basic strength of a password entered by the user.

## Version 0.1

This is an educational tool for learning Python and GUI programming. It works fully locally — no password is ever stored, sent, or logged.

### Features

- Password input field with the password masked by default.
- "Show password" checkbox to reveal / hide the entered password.
- "Check Password" button that evaluates the password against basic strength rules.
- Result displayed as **Weak**, **Medium**, or **Strong**, with color-coded feedback.
- Shows which rules passed and which rules need improvement, plus suggestions.
- "Clear" button to reset the input and remove the previous result.
- Pressing **Enter** in the password field also triggers the check.

### Strength percentage

The result includes a strength percentage from **0% to 100%** in **1% steps**, calculated with a weighted score based on rule importance:

- At least 8 characters long: 30
- Uppercase letter: 10
- Lowercase letter: 10
- Digit: 15
- Special character: 10

A perfect password scores **100%**. The percentage is derived from the weighted rule checks.

### Strength meter

The result area includes a visual strength meter bar that fills proportionally to the strength percentage (0–100%). The bar color matches the strength: red for Weak, amber for Medium, green for Strong.

### Strength meter

The result area includes a visual strength meter bar that fills proportionally to the strength percentage (0–100%). The bar color matches the strength: red for Weak, amber for Medium, green for Strong.

### Rules

Version 0.1 checks the following basic rules:

1. At least 8 characters long.
2. Contains at least one uppercase letter.
3. Contains at least one lowercase letter.
4. Contains at least one digit.
5. Contains at least one special character (e.g. `!`, `@`, `#`, `$`).

Scoring:

| Rules passed | Strength   |
| ------------ | ---------- |
| 0–2          | Weak       |
| 3–4          | Medium     |
| 5            | Strong     |

### Input validation

If the input is empty, a clear message is displayed asking the user to enter a password.

### Password evaluation API

The password evaluation logic is kept separate from the GUI so it can be reused and tested independently:

- `check_password_rules(password) -> tuple[RuleCheck, ...]` — runs all strength rules and returns per-rule results.
- `evaluate_password(password) -> StrengthResult` — returns the overall strength, checks, counts, and suggestions.

Supporting types:

- `StrengthLevel` enum with values `Weak`, `Medium`, and `Strong`.
- `RuleCheck` dataclass with `label` and `passed`.
- `StrengthResult` dataclass with `strength`, `checks`, `passed_count`, `failed_count`, and `suggestions`.

### Privacy and security

- No passwords are saved to a file or database.
- No passwords are sent to an online service or API.
- No passwords are printed to the terminal or logs.
- The result is a basic local estimate, not a guarantee that a password is secure.

## Getting started

The project requires Python 3 and the Tkinter library, which is part of the Python standard library — no external packages are needed.

```bash
python main.py
```

## Project structure

```
password-strength-checker/
|
|-- main.py
|-- README.md
|-- screenshots/
|-- tests/
```

For version 0.1 the application is kept in a single file (`main.py`). Additional modules, tests, and screenshots may be added in future versions.

## Future ideas (not part of version 0.1)

- v0.2: Improve the visual layout and add clearer result indicators.
- v0.3: Add unit tests for the password evaluation logic.
- v0.4: Add configurable password rules.
- v0.5: Add an optional passphrase quality check.
- v1.0: Package the application for easier installation and write full documentation.
