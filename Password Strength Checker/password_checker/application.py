"""Application lifecycle for the Password Strength Checker."""

import tkinter as tk

from .gui import PasswordStrengthCheckerApp


def run(root: tk.Tk) -> None:
    """Run the Password Strength Checker on the given Tkinter root window."""
    PasswordStrengthCheckerApp(root)
    root.mainloop()
