"""Password Strength Checker - version 0.2.

A small local Tkinter desktop application that checks the basic
strength of a password entered by the user.

Version 0.2 checks the user against a small set of basic rules:
  1. At least 8 characters long.
  2. Contains at least one uppercase letter.
  3. Contains at least one lowercase letter.
  4. Contains at least one digit.
  5. Contains at least one special character.

Version 0.2 separates basic rule compliance from an actual security
assessment: the strength label reflects basic rule compliance, while the
percentage is presented as "Rule Coverage" and is a weighted rule
coverage indicator (0-100%). It is not an entropy score and not a
scientifically valid security measurement.

Scoring:
  0-2 rules passed -> Weak
  3-4 rules passed -> Medium
  5 rules passed   -> Strong

This is a basic educational estimate, not a guarantee that a password
is secure. No password is ever stored, transmitted, or logged. The
result is a basic heuristic and does not measure real password security.

Design note (version 0.2 visual upgrade):
  The interface uses a purple / blue / green color theme.
"""

import string
from dataclasses import dataclass
from enum import Enum
from typing import Tuple

import tkinter as tk

# Basic rule threshold for this educational tool (not a universal security recommendation).
MIN_LENGTH = 8
SPECIAL_CHARACTERS = frozenset(string.punctuation)

PASSWORD_RULES = (
    ("At least 8 characters long", lambda pwd: len(pwd) >= MIN_LENGTH),
    ("Contains an uppercase letter", lambda pwd: any(c.isupper() for c in pwd)),
    ("Contains a lowercase letter", lambda pwd: any(c.islower() for c in pwd)),
    ("Contains a digit", lambda pwd: any(c.isdigit() for c in pwd)),
    ("Contains a special character", lambda pwd: any(c in SPECIAL_CHARACTERS for c in pwd)),
)


class StrengthLevel(str, Enum):
    """Overall password strength result."""

    WEAK = "Weak"
    MEDIUM = "Medium"
    STRONG = "Strong"


@dataclass(frozen=True)
class RuleCheck:
    """Outcome of a single password rule check."""

    label: str
    passed: bool


@dataclass(frozen=True)
class StrengthResult:
    """Complete result of a password strength evaluation."""

    strength: StrengthLevel
    checks: Tuple[RuleCheck, ...]
    passed_count: int
    failed_count: int
    suggestions: Tuple[str, ...] = ()

    @property
    def is_strong(self) -> bool:
        return self.strength is StrengthLevel.STRONG


def check_password_rules(password: str) -> Tuple[RuleCheck, ...]:
    """Run all strength rules against the password and return the raw checks."""
    password = password or ""
    return tuple(
        RuleCheck(label=label, passed=bool(rule(password)))
        for label, rule in PASSWORD_RULES
    )


def evaluate_password(password: str) -> StrengthResult:
    """Evaluate the password against the basic strength rules.

    Returns a StrengthResult with the overall strength, per-rule checks,
    and improvement suggestions for failed rules.
    """
    checks = check_password_rules(password)
    passed_count = sum(1 for check in checks if check.passed)
    failed_count = len(checks) - passed_count

    if passed_count >= len(checks):
        strength = StrengthLevel.STRONG
    elif passed_count >= 3:
        strength = StrengthLevel.MEDIUM
    else:
        strength = StrengthLevel.WEAK

    suggestions = []
    for check in checks:
        if check.passed:
            continue
        if check.label == "At least 8 characters long":
            suggestions.append(f"Add at least {MIN_LENGTH} characters.")
        elif check.label == "Contains an uppercase letter":
            suggestions.append("Add at least one uppercase letter (A-Z).")
        elif check.label == "Contains a lowercase letter":
            suggestions.append("Add at least one lowercase letter (a-z).")
        elif check.label == "Contains a digit":
            suggestions.append("Add at least one number (0-9).")
        elif check.label == "Contains a special character":
            suggestions.append("Add at least one special character (e.g. ! @ # $).")

    return StrengthResult(
        strength=strength,
        checks=checks,
        passed_count=passed_count,
        failed_count=failed_count,
        suggestions=tuple(suggestions),
    )


STRENGTH_WEIGHTS = {
    "At least 8 characters long": 30.0,
    "Contains an uppercase letter": 10.0,
    "Contains a lowercase letter": 10.0,
    "Contains a digit": 15.0,
    "Contains a special character": 10.0,
}


def calculate_rule_coverage(result: StrengthResult) -> int:
    """Return the weighted rule coverage percentage (0-100) from a StrengthResult.

    This measures how much of the basic weighted rules the password satisfies.
    It is a rule-coverage heuristic, not an actual security assessment.
    """
    if not result.checks:
        return 0
    total_weight = sum(STRENGTH_WEIGHTS.values())
    score = sum(STRENGTH_WEIGHTS.get(check.label, 0.0) for check in result.checks if check.passed)
    percent = int(round(100.0 * score / total_weight))
    return max(0, min(100, percent))


class PasswordStrengthCheckerApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.password_var = tk.StringVar()
        self.show_var = tk.BooleanVar(value=False)
        self.result_strength = tk.StringVar(value="Enter a password and click 'Check Password'.")

        root.title("Password Strength Checker")
        root.geometry("460x480")
        root.configure(bg="#f6f4ff")

        # Title
        tk.Label(
            root,
            text="Password Strength Checker",
            font=("TkDefaultFont", 20, "bold"),
            bg="#f6f4ff",
            fg="#5b21b6",
        ).pack(pady=(14, 0))

        # Instruction
        tk.Label(
            root,
            text="Enter a password to check its strength:",
            font=("TkDefaultFont", 11),
            bg="#f6f4ff",
            fg="#4c1d95",
        ).pack(pady=(10, 2))

        # Password entry + show/hide checkbox
        entry_frame = tk.Frame(root, bg="#f6f4ff")
        entry_frame.pack(pady=8, fill="x", padx=30)

        self.entry = tk.Entry(
            entry_frame,
            textvariable=self.password_var,
            show="*",
            width=40,
            font=("TkDefaultFont", 12),
            bg="#ffffff",
            relief="flat",
            bd=1,
            highlightthickness=2,
            highlightbackground="#c4b5fd",
            highlightcolor="#7c3aed",
        )
        self.entry.pack(side="left", fill="x", expand=True, padx=(0, 8), pady=2)
        self.entry.bind("<Return>", lambda event: self.check_password())

        self.show_check = tk.Checkbutton(
            entry_frame,
            text="Show password",
            variable=self.show_var,
            command=self.toggle_show,
            bg="#f6f4ff",
            fg="#4c1d95",
            font=("TkDefaultFont", 10),
            activebackground="#ede9fe",
        )
        self.show_check.pack(side="left")

        # Buttons
        button_frame = tk.Frame(root, bg="#f6f4ff")
        button_frame.pack(pady=6)

        self.check_button = tk.Button(
            button_frame,
            text="Check Password",
            command=self.check_password,
            bg="#7c3aed",
            fg="#ffffff",
            font=("TkDefaultFont", 11, "bold"),
            padx=14,
            pady=5,
            relief="flat",
        )
        self.check_button.pack(side="left", padx=4)

        self.clear_button = tk.Button(
            button_frame,
            text="Clear",
            command=self.clear_password,
            bg="#e0e7ff",
            fg="#3730a3",
            font=("TkDefaultFont", 11, "bold"),
            padx=14,
            pady=5,
            relief="flat",
        )
        self.clear_button.pack(side="left", padx=4)

        # Result label
        self.result_label = tk.Label(
            root,
            textvariable=self.result_strength,
            font=("TkDefaultFont", 14, "bold"),
            bg="#f6f4ff",
            fg="#5b21b6",
            wraplength=420,
            text="Strength result will appear here.",
        )
        self.result_label.pack(pady=10)

        # Strength meter (visual bar, fills based on percentage)
        meter_parent = tk.Frame(root, bg="#f6f4ff")
        meter_parent.pack(pady=(0, 8), padx=30, fill="x")

        self.meter_bg = tk.Frame(meter_parent, bg="#e5e7eb", height=12, width=380)
        self.meter_bg.pack(fill="x")

        self.meter_fill = tk.Frame(self.meter_bg, bg="#dc2626", height=12, width=0)
        self.meter_fill.pack(side="left")

        # Rules display
        self.rules_text = tk.Text(
            root, height=8, width=62, state="disabled", wrap="word", font=("TkDefaultFont", 10)
        )
        self.rules_text.pack(pady=4, padx=30, fill="x")
        self.rules_text.pack_propagate(False)
        self.rules_text.tag_configure("pass", foreground="#16a34a", font=("TkDefaultFont", 10, "bold"))
        self.rules_text.tag_configure("fail", foreground="#dc2626", font=("TkDefaultFont", 10, "bold"))
        self.rules_text.tag_configure("suggest", foreground="#2563eb", font=("TkDefaultFont", 10))

        # Disclaimer
        tk.Label(
            root,
            text="This is a basic estimate, not a guarantee that a password is secure.",
            font=("TkDefaultFont", 8),
            bg="#f6f4ff",
            fg="#6b7280",
            wraplength=420,
        ).pack(pady=(6, 14))

    def toggle_show(self) -> None:
        """Show or hide the password based on the checkbox state."""
        if self.show_var.get():
            self.entry.config(show="")
        else:
            self.entry.config(show="*")

    def check_password(self) -> None:
        password = self.password_var.get()

        if password == "":
            self.result_strength.set("Please enter a password.")
            self.meter_fill.config(width=0)
            self.clear_rules_display()
            return

        result = evaluate_password(password)
        percent = calculate_rule_coverage(result)
        self.result_strength.set(f"Strength: {result.strength.value} (Rule Coverage: {percent}%)")
        self.result_label.config(fg=self.strength_color(result.strength))
        self.meter_fill.config(bg=self.strength_color(result.strength), width=int(380 * percent / 100))
        self.display_rules(result)

    @staticmethod
    def strength_color(strength: StrengthLevel) -> str:
        if strength is StrengthLevel.STRONG:
            return "#16a34a"  # green
        if strength is StrengthLevel.MEDIUM:
            return "#d97706"  # amber
        return "#dc2626"  # red

    def display_rules(self, result: StrengthResult) -> None:
        lines = []
        for check in result.checks:
            tag = "pass" if check.passed else "fail"
            marker = "PASS" if check.passed else "FAIL"
            lines.append((tag, f"{marker}: {check.label}"))
        for suggestion in result.suggestions:
            lines.append(("suggest", f"Suggestion: {suggestion}"))

        self.rules_text.config(state="normal")
        self.rules_text.delete("1.0", tk.END)
        for tag, line in lines:
            self.rules_text.insert(tk.END, line + "\n", tag)
        self.rules_text.config(state="disabled")

    def clear_rules_display(self) -> None:
        self.rules_text.config(state="normal")
        self.rules_text.delete("1.0", tk.END)
        self.rules_text.config(state="disabled")

    def clear_password(self) -> None:
        self.password_var.set("")
        self.show_var.set(False)
        self.entry.config(show="*")
        self.result_strength.set("Strength result will appear here.")
        self.result_label.config(fg="#5b21b6")
        self.meter_fill.config(width=0)
        self.clear_rules_display()


def main() -> None:
    root = tk.Tk()
    app = PasswordStrengthCheckerApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
