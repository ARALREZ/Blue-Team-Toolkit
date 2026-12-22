# Architecture

## Overview

The Password Strength Checker is a small local Tkinter desktop application.
Version 0.4 adds local common-password detection on top of the v0.2/v0.3
basic rule functionality.

## Modules

- `main.py` — application entry point. Creates the Tkinter root and runs
  the application.
- `password_checker/__init__.py` — public API of the package.
- `password_checker/application.py` — application composition root and
  lifecycle (creates and runs the GUI).
- `password_checker/gui.py` — Tkinter interface (`PasswordStrengthCheckerApp`).
- `password_checker/models.py` — data models (enums and dataclasses).
- `password_checker/config.py` — central configuration (constants).
- `password_checker/rules.py` — basic password rules and checks.
- `password_checker/scoring.py` — weighted rule coverage calculation.
- `password_checker/evaluator.py` — password evaluation and suggestions.
- `password_checker/common_passwords.py` — local common-password list and detection.

## Data flow

1. The user enters a password in the Tkinter entry field.
2. The user triggers the check (button or Enter key).
3. The GUI calls `evaluator.evaluate_password(password)`.
4. The evaluator returns a `StrengthResult` with classification, checks and
   suggestions.
5. The GUI calls `scoring.calculate_rule_coverage(result)`.
6. The GUI updates the result label, strength meter and rules display.

The GUI is independent from the password evaluation logic; the core logic
does not require Tkinter.

## Design decisions

- Basic rule compliance is separated from the security assessment.
- The percentage shown to the user is a weighted **Rule Coverage**
  indicator, not a security score.
- Passwords are never stored, transmitted or logged.
