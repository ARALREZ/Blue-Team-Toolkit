"""Password Strength Checker - version 0.4.

A small local Tkinter desktop application that checks the basic
strength of a password entered by the user.

Version 0.4 adds detection of passwords from a small built-in list of
commonly used passwords. A password found in that list is never
classified as Strong, even when it satisfies all basic rules.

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
