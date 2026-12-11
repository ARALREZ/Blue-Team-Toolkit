"""Application composition root and lifecycle for the Password Strength Checker."""

import tkinter as tk

from .gui import PasswordStrengthCheckerApp


def create_app(root: tk.Tk) -> PasswordStrengthCheckerApp:
    """Create the Password Strength Checker application."""
    return PasswordStrengthCheckerApp(root)


def run(root: tk.Tk) -> None:
    """Run the application on the given Tkinter root window."""
    create_app(root)
    root.mainloop()
