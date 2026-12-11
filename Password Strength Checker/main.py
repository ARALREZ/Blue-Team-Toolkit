"""Password Strength Checker - version 0.3.

A small local Tkinter desktop application that checks the basic
strength of a password entered by the user.

Version 0.3 organizes the existing v0.2 functionality into a small
`password_checker` package while preserving the original behaviour:
basic rule compliance, weighted rule coverage, suggestions and the
Tkinter interface.

This is a basic educational estimate, not a guarantee that a password
is secure. No password is ever stored, transmitted, or logged.
"""

import tkinter as tk

from password_checker.application import run


def main() -> None:
    """Create the Tkinter root window and run the application."""
    root = tk.Tk()
    run(root)


if __name__ == "__main__":
    main()
