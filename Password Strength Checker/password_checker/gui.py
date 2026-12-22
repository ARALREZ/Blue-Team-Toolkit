"""Tkinter graphical interface for the Password Strength Checker."""

import tkinter as tk

from .common_passwords import COMMON_PASSWORD_WARNING
from .evaluator import evaluate_password
from .models import StrengthLevel, StrengthResult
from .scoring import calculate_rule_coverage

BACKGROUND = "#0f172a"
PANEL = "#1e293b"
ENTRY_BACKGROUND = "#0b1220"
TEXT = "#e6edf3"
MUTED = "#94a3b8"
ACCENT = "#10b981"
SUCCESS = "#22c55e"
WARNING = "#f59e0b"
DANGER = "#ef4444"
TRACK = "#0b1220"
BORDER = "#334155"


class PasswordStrengthCheckerApp:
    """Tkinter desktop application for checking basic password strength."""

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.password_var = tk.StringVar()
        self.show_var = tk.BooleanVar(value=False)
        self.result_strength = tk.StringVar(
            value="Enter a password and click 'Check Password'."
        )

        root.title("Password Strength Checker")
        root.geometry("460x540")
        root.configure(bg=BACKGROUND)

        # Title
        tk.Label(
            root,
            text="Password Strength Checker",
            font=("TkDefaultFont", 20, "bold"),
            bg=BACKGROUND,
            fg=TEXT,
        ).pack(pady=(18, 0))

        # Instruction
        tk.Label(
            root,
            text="Enter a password to check its strength:",
            font=("TkDefaultFont", 11),
            bg=BACKGROUND,
            fg=MUTED,
        ).pack(pady=(8, 2))

        # Password entry + show/hide checkbox
        entry_frame = tk.Frame(root, bg=BACKGROUND)
        entry_frame.pack(pady=12, fill="x", padx=30)

        self.entry = tk.Entry(
            entry_frame,
            textvariable=self.password_var,
            show="*",
            width=40,
            font=("TkDefaultFont", 12),
            bg=ENTRY_BACKGROUND,
            fg=TEXT,
            insertbackground=TEXT,
            relief="flat",
            bd=1,
            highlightthickness=2,
            highlightbackground=BORDER,
            highlightcolor=ACCENT,
        )
        self.entry.pack(side="left", fill="x", expand=True, padx=(0, 10), pady=2)
        self.entry.bind("<Return>", lambda event: self.check_password())

        self.show_check = tk.Checkbutton(
            entry_frame,
            text="Show password",
            variable=self.show_var,
            command=self.toggle_show,
            bg=BACKGROUND,
            fg=MUTED,
            font=("TkDefaultFont", 10),
            activebackground=BACKGROUND,
        )
        self.show_check.pack(side="left")

        # Buttons
        button_frame = tk.Frame(root, bg=BACKGROUND)
        button_frame.pack(pady=10)

        self.check_button = tk.Button(
            button_frame,
            text="Check Password",
            command=self.check_password,
            bg=ACCENT,
            fg="#052e16",
            font=("TkDefaultFont", 11, "bold"),
            padx=18,
            pady=6,
            relief="flat",
        )
        self.check_button.pack(side="left", padx=6)

        self.clear_button = tk.Button(
            button_frame,
            text="Clear",
            command=self.clear_password,
            bg=BORDER,
            fg=TEXT,
            font=("TkDefaultFont", 11, "bold"),
            padx=18,
            pady=6,
            relief="flat",
        )
        self.clear_button.pack(side="left", padx=6)

        # Result panel
        self.result_frame = tk.Frame(root, bg=PANEL)
        self.result_frame.pack(pady=(0, 10), padx=30, fill="x")

        self.result_label = tk.Label(
            self.result_frame,
            textvariable=self.result_strength,
            font=("TkDefaultFont", 16, "bold"),
            bg=PANEL,
            fg=self.strength_color(StrengthLevel.STRONG),
            wraplength=400,
            text="Strength result will appear here.",
        )
        self.result_label.pack(pady=(16, 0))

        # Strength meter
        meter_parent = tk.Frame(self.result_frame, bg=PANEL)
        meter_parent.pack(fill="x", padx=12, pady=(0, 14))

        self.meter_bg = tk.Frame(meter_parent, bg=TRACK, height=12, width=380)
        self.meter_bg.pack(fill="x")

        self.meter_fill = tk.Frame(self.meter_bg, bg=DANGER, height=12, width=0)
        self.meter_fill.pack(side="left")

        # Warning shown only when the password is a common password.
        self.warning_label = tk.Label(
            self.result_frame,
            text="",
            font=("TkDefaultFont", 10, "bold"),
            bg=PANEL,
            fg=WARNING,
            wraplength=400,
        )
        self.warning_label.pack_forget()

        # Rules display
        self.rules_text = tk.Text(
            root,
            height=8,
            width=62,
            state="disabled",
            wrap="word",
            font=("TkDefaultFont", 10),
            bg=ENTRY_BACKGROUND,
            fg=TEXT,
        )
        self.rules_text.pack(pady=4, padx=30, fill="x")
        self.rules_text.pack_propagate(False)
        self.rules_text.tag_configure(
            "pass", foreground=SUCCESS, font=("TkDefaultFont", 10, "bold")
        )
        self.rules_text.tag_configure(
            "fail", foreground=DANGER, font=("TkDefaultFont", 10, "bold")
        )
        self.rules_text.tag_configure(
            "suggest", foreground="#60a5fa", font=("TkDefaultFont", 10)
        )

        # Disclaimer
        tk.Label(
            root,
            text="This is a basic estimate, not a guarantee that a password is secure.",
            font=("TkDefaultFont", 8),
            bg=BACKGROUND,
            fg=MUTED,
            wraplength=400,
        ).pack(pady=(8, 14))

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
            self.update_common_warning(False)
            self.clear_rules_display()
            return

        result = evaluate_password(password)
        percent = calculate_rule_coverage(result)
        self.result_strength.set(
            f"Strength: {result.strength.value} (Rule Coverage: {percent}%)"
        )
        self.result_label.config(fg=self.strength_color(result.strength))
        self.meter_fill.config(
            bg=self.strength_color(result.strength),
            width=int(380 * percent / 100),
        )
        self.display_rules(result)
        self.update_common_warning(result.is_common)

    @staticmethod
    def strength_color(strength: StrengthLevel) -> str:
        if strength is StrengthLevel.STRONG:
            return SUCCESS  # green
        if strength is StrengthLevel.MEDIUM:
            return WARNING  # amber
        return DANGER  # red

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

    def update_common_warning(self, is_common: bool) -> None:
        """Show or hide the common-password warning."""
        if is_common:
            self.warning_label.config(text=COMMON_PASSWORD_WARNING, fg=WARNING)
            self.warning_label.pack(fill="x", padx=12, pady=(0, 10))
        else:
            self.warning_label.config(text="")
            self.warning_label.pack_forget()

    def clear_password(self) -> None:
        self.password_var.set("")
        self.show_var.set(False)
        self.entry.config(show="*")
        self.result_strength.set("Strength result will appear here.")
        self.result_label.config(fg=self.strength_color(StrengthLevel.STRONG))
        self.meter_fill.config(width=0)
        self.update_common_warning(False)
        self.clear_rules_display()
