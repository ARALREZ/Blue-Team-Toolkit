# Password Strength Checker

A small desktop application built with Python and Tkinter that checks the basic strength of a password entered by the user.

## Version 0.2

This is an educational tool for learning Python and GUI programming. It works fully locally — no password is ever stored, sent, or logged.

### Features

- Password input field with the password masked by default.
- "Show password" checkbox to reveal / hide the entered password.
- "Check Password" button that evaluates the password against basic strength rules.
- Enter key support in the password field.
- Result displayed as **Weak**, **Medium**, or **Strong**, with color-coded feedback.
- Strength meter bar that fills proportionally to the rule coverage percentage.
- Shows which rules passed and which rules need improvement, plus suggestions.
- "Clear" button to reset the input and remove the previous result.

### Password evaluation

Version 0.2 separates basic rule compliance from an actual security assessment:

- **Basic check**: classifies the password as **Weak**, **Medium**, or **Strong** based on how many of the five basic rules it satisfies (0–2 Weak, 3–4 Medium, 5 Strong).
- **Rule Coverage**: a weighted percentage from **0% to 100%** in **1% steps**, derived from weighted rule importance (length 30, uppercase 10, lowercase 10, digit 15, special 10).

The percentage is a rule-coverage heuristic, not a scientifically accurate measure of password security.

### Strength levels and rule coverage

1. **Strength** — the basic compliance classification based on the number of rules passed:
   - 0–2 rules passed → **Weak**
   - 3–4 rules passed → **Medium**
   - 5 rules passed → **Strong**

2. **Rule Coverage** — the weighted percentage of basic rules satisfied:
   - At least 8 characters long: 30
   - Uppercase letter: 10
   - Lowercase letter: 10
   - Digit: 15
   - Special character: 10
   - Total weight: 75
   - A password satisfying all five basic rules scores **100%**.
   - The value is rounded to whole numbers.

### Basic password rules

Version 0.2 checks the following basic rules:

1. At least 8 characters long.
2. Contains at least one uppercase letter.
3. Contains at least one lowercase letter.
4. Contains at least one digit.
5. Contains at least one special character (e.g. `!`, `@`, `#`, `$`).

### Input validation

- Empty input: a clear message asks the user to enter a password.
- Whitespace-only passwords are evaluated as passwords and will fail the basic rules.
- Leading and trailing spaces are not stripped; passwords are evaluated as entered.

### Password evaluation API

- `check_password_rules(password) -> tuple[RuleCheck, ...]` — runs all strength rules and returns per-rule results.
- `evaluate_password(password) -> StrengthResult` — returns the overall basic strength, checks, counts, and suggestions.
- `calculate_rule_coverage(result) -> int` — returns the weighted rule coverage percentage (0–100) from a `StrengthResult`.

Supporting types: `StrengthLevel`, `RuleCheck`, `StrengthResult`.

### Privacy and security

- No passwords are saved to a file or database.
- No passwords are sent to an online service or API.
- No passwords are printed to the terminal or logs.
- The result is a basic estimate, not a guarantee that a password is secure.

## Getting started

The project requires Python 3 and the Tkinter library, which is part of the Python standard library — no external packages are needed.

```bash
python main.py
```

## Running tests

```bash
python -m unittest discover -s tests -v
```

## Project structure

```
password-strength-checker/
|
|-- main.py
|-- README.md
|-- specification-v0.1.txt
|-- tests/
|   |-- test_password_rules.py
|   |-- test_password_evaluation.py
|   |-- test_input_validation.py
|   `-- test_strength_scoring.py
```

## Future ideas (not part of version 0.2)

- v0.3: Improve the visual layout further and add clearer result indicators.
- v0.4: Add configurable password rules.
- v0.5: Add an optional passphrase quality check.
- v1.0: Package the application for easier installation and write full documentation.

## Disclaimer

This is a basic educational tool, not an enterprise-grade password auditing solution.
