# Password Strength Checker

A small desktop application built with Python and Tkinter that checks the basic strength of a password entered by the user.

## Version 0.4

This is an educational tool for learning Python and GUI programming. It works fully locally — no password is ever stored, sent, or logged.

Version 0.4 adds detection of passwords from a small built-in list of commonly used passwords.

### Features

- Password input field with the password masked by default.
- "Show password" checkbox to reveal / hide the entered password.
- "Check Password" button that evaluates the password against basic strength rules.
- Result displayed as **Weak**, **Medium**, or **Strong**, with color-coded feedback.
- Shows which rules passed and which rules need improvement, plus suggestions.
- Strength percentage presented as **Rule Coverage** (**0% to 100%**) in **1% steps**, calculated with a weighted score based on rule importance.
- Warning banner for passwords that appear in the built-in common-password list, with an explanation of why the password was flagged.
- "Clear" button to reset the input and remove the previous result.
- Pressing **Enter** in the password field also triggers the check.

### Strength levels, rule coverage and final assessment

The result contains two distinct concepts that should not be confused:

1. **Final Assessment** — the strength shown to the user. It is based on the basic rules **and** the local common-password list:
   - Password found in the common-password list → **Weak**.
   - Password satisfies all five basic rules but is still a common password → **Weak**.
   - 0–2 basic rules passed → **Weak**.
   - 3–4 basic rules passed → **Medium**.
   - All five basic rules passed (and the password is not common) → **Strong**.

2. **Rule Coverage** — the weighted percentage of basic rules satisfied:
   - At least 8 characters long: 30
   - Uppercase letter: 10
   - Lowercase letter: 10
   - Digit: 15
   - Special character: 10
   - Total weight: 75

   A password satisfying all five basic rules scores **100%**. The value is rounded to whole numbers.

Neither value is an actual security assessment. Rule Coverage is a weighted completion score, not an entropy measurement or a scientifically valid security measurement.

### Basic password rules

Version 0.4 checks the following basic rules:

1. At least 8 characters long.
2. Contains at least one uppercase letter.
3. Contains at least one lowercase letter.
4. Contains at least one digit.
5. Contains at least one special character (e.g. `!`, `@`, `#`, `$`).

### Common-password detection

Version 0.4 checks the entered password against a small, built-in list of commonly used passwords, for example:

- `password`
- `password1!`
- `12345678`
- `qwerty123`
- `admin123`
- `letmein`
- `welcome1`

Behavior:

- The comparison is case-insensitive.
- The list is stored locally inside the project (`password_checker/common_passwords.py`); no external service or API is queried.
- A password found in the list never receives a **Strong** classification and triggers a visible warning in the GUI.

Limitations of the local list:

- The list is small and manually curated for this educational tool; it is illustrative, not comprehensive.
- It does not include a full breach database and does not claim to detect every weak or compromised password.

### Limitations of the evaluation

- The application is a basic heuristic and is not a substitute for professional password auditing.
- A predictable password (for example `Password1!`) can satisfy all five basic rules; version 0.4 classifies such passwords as **Weak** when they appear in the local common-password list. The list is illustrative and not comprehensive.
- No dictionary, breach, or entropy checks are performed beyond the small local list.

### Input behavior

- The minimum length rule uses a threshold of 8 characters; this is a configurable basic rule for the educational tool and not a universal security recommendation.
- Empty strings and whitespace-only passwords are distinguished; passwords are not stripped or normalized before evaluation.
- Unicode characters and long passwords are handled.

### Privacy and security

- No passwords are saved to a file or database.
- No passwords are sent to an online service or API.
- No passwords are printed to the terminal or application logs.
- The result is a basic estimate, not a guarantee that a password is secure.

### User interface

The v0.4 graphical interface uses a modern dark cybersecurity theme:

- Deep slate background (`#0f172a`).
- Slate panel surfaces for result areas (`#1e293b`).
- Dark password entry field (`#0b1220`) with a green accent for focus and the primary action.
- Result colors: green for Strong, amber for Medium, red for Weak.
- Strength meter bar inside the result panel.
- Rules display with PASS / FAIL markers and suggestions.

The main window is sized `460x540` and keeps a clear visual hierarchy.

When the entered password is detected as a common password, a warning banner appears in the result panel (amber) with the explanation of why the password was flagged. The final strength result is then shown as **Weak** even when the basic rule coverage is high (for example 100%).

### Getting started

The project requires Python 3 and the Tkinter library, which is part of the Python standard library — no external packages are needed.

```bash
python main.py
```

### Development setup

The development tooling uses `ruff` (lint and format) and `mypy` (static type checking), configured in `pyproject.toml`.

```bash
python -m pip install --upgrade pip
python -m pip install ruff mypy
```

### Running the tests and quality checks

The automated test suite uses the Python standard library `unittest` framework. Quality checks use `ruff` and `mypy`.

```bash
python -m unittest discover -s tests -v
ruff check .
ruff format --check .
mypy password_checker
```

The same checks are executed by the GitHub Actions CI workflow.

### Architecture

The application code lives in the `password_checker` package:

- `main.py` — application entry point.
- `password_checker/application.py` — application lifecycle and coordination.
- `password_checker/gui.py` — Tkinter interface.
- `password_checker/models.py` — data models.
- `password_checker/config.py` — configuration.
- `password_checker/rules.py` — password rules.
- `password_checker/scoring.py` — rule coverage scoring.
- `password_checker/evaluator.py` — password evaluation.

See `docs/architecture.md` for details.

### Project structure

```
Password Strength Checker/
|-- main.py
|-- pyproject.toml
|-- README.md
|-- specification-v0.1.txt
|-- docs/
|   |-- architecture.md
|   `-- testing.md
|-- password_checker/
|   |-- __init__.py
|   |-- application.py
|   |-- gui.py
|   |-- config.py
|   |-- evaluator.py
|   |-- models.py
|   |-- rules.py
|   `-- scoring.py
|-- tests/
|   |-- integration/
|   `-- unit/
`-- .github/
    `-- workflows/
        `-- ci.yml
```

### Future ideas (not part of version 0.4)

- v0.5: Add an optional passphrase quality check.
- v1.0: Package the application for easier installation and write full documentation.
