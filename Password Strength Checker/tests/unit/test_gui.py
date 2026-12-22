"""Headless-safe GUI smoke tests for the Password Strength Checker."""

import tkinter as tk
import unittest

from password_checker.gui import PasswordStrengthCheckerApp

try:
    probe_root = tk.Tk()
    probe_root.destroy()
    TK_AVAILABLE = True
except tk.TclError:
    TK_AVAILABLE = False


@unittest.skipUnless(TK_AVAILABLE, "No display available for Tkinter GUI tests.")
class PasswordStrengthCheckerGuiTestCase(unittest.TestCase):
    """Smoke tests for the Tkinter application behaviour."""

    def setUp(self) -> None:
        self.root = tk.Tk()
        self.app = PasswordStrengthCheckerApp(self.root)

    def tearDown(self) -> None:
        self.root.destroy()

    def test_check_updates_strength_and_meter(self) -> None:
        self.app.password_var.set("Str0ng!Pass1")
        self.app.check_password()
        self.assertEqual(
            self.app.result_strength.get(),
            "Strength: Strong (Rule Coverage: 100%)",
        )
        self.assertEqual(self.app.meter_fill.cget("width"), 380)

    def test_common_password_shows_warning_and_weak_result(self) -> None:
        self.app.password_var.set("password")
        self.app.check_password()
        self.assertEqual(
            self.app.result_strength.get(),
            "Strength: Weak (Rule Coverage: 53%)",
        )
        self.assertTrue(self.app.warning_label.cget("text"))

    def test_clear_resets_interface(self) -> None:
        self.app.password_var.set("Str0ng!Pass1")
        self.app.check_password()
        self.app.clear_password()
        self.assertEqual(self.app.password_var.get(), "")
        self.assertEqual(
            self.app.result_strength.get(), "Strength result will appear here."
        )
        self.assertEqual(self.app.meter_fill.cget("width"), 0)
        self.assertEqual(self.app.warning_label.cget("text"), "")


if __name__ == "__main__":
    unittest.main()
