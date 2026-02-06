import customtkinter as ctk
import re
import secrets
import string

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class PasswordStrengthApp(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("Password Strength Analyzer")
        self.geometry("440x520")
        self.resizable(False, False)

        # Title
        self.title_label = ctk.CTkLabel(
            self,
            text="🔐 Password Strength Analyzer",
            font=("Segoe UI", 20, "bold")
        )
        self.title_label.pack(pady=20)

        # Password Entry
        self.password_entry = ctk.CTkEntry(
            self,
            width=320,
            placeholder_text="Enter your password",
            show="•"
        )
        self.password_entry.pack(pady=10)
        self.password_entry.bind("<KeyRelease>", self.check_strength)

        # Buttons Frame
        self.btn_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.btn_frame.pack(pady=8)

        self.show_password = False
        self.toggle_btn = ctk.CTkButton(
            self.btn_frame,
            text="Show",
            width=100,
            command=self.toggle_password
        )
        self.toggle_btn.grid(row=0, column=0, padx=6)

        self.copy_btn = ctk.CTkButton(
            self.btn_frame,
            text="Copy",
            width=100,
            command=self.copy_to_clipboard
        )
        self.copy_btn.grid(row=0, column=1, padx=6)

        # Generate Button
        self.generate_btn = ctk.CTkButton(
            self,
            text="Generate Strong Password",
            width=260,
            command=self.generate_password
        )
        self.generate_btn.pack(pady=12)

        # Strength Label
        self.strength_label = ctk.CTkLabel(
            self,
            text="Strength: ",
            font=("Segoe UI", 16, "bold")
        )
        self.strength_label.pack(pady=15)

        # Checklist Frame
        self.checklist_frame = ctk.CTkFrame(self)
        self.checklist_frame.pack(padx=20, fill="x")

        self.rules = {
            "length": ctk.CTkLabel(self.checklist_frame, text="• At least 8 characters"),
            "uppercase": ctk.CTkLabel(self.checklist_frame, text="• Uppercase letter"),
            "lowercase": ctk.CTkLabel(self.checklist_frame, text="• Lowercase letter"),
            "number": ctk.CTkLabel(self.checklist_frame, text="• Number"),
            "special": ctk.CTkLabel(self.checklist_frame, text="• Special character")
        }

        for label in self.rules.values():
            label.pack(anchor="w", padx=15, pady=3)

    def toggle_password(self):
        self.show_password = not self.show_password
        self.password_entry.configure(show="" if self.show_password else "•")
        self.toggle_btn.configure(text="Hide" if self.show_password else "Show")

    def copy_to_clipboard(self):
        password = self.password_entry.get()
        if password:
            self.clipboard_clear()
            self.clipboard_append(password)
            self.strength_label.configure(
                text="Password copied to clipboard ✅",
                text_color="lightgreen"
            )

    def generate_password(self):
        length = secrets.choice(range(12, 17))
        chars = string.ascii_letters + string.digits + "!@#$%^&*()_+-="
        password = "".join(secrets.choice(chars) for _ in range(length))

        self.password_entry.delete(0, "end")
        self.password_entry.insert(0, password)
        self.check_strength()

    def check_strength(self, event=None):
        password = self.password_entry.get()
        score = 0

        conditions = {
            "length": len(password) >= 8,
            "uppercase": bool(re.search(r"[A-Z]", password)),
            "lowercase": bool(re.search(r"[a-z]", password)),
            "number": bool(re.search(r"[0-9]", password)),
            "special": bool(re.search(r"[!@#$%^&*(),.?\":{}|<>_+=-]", password))
        }

        for key, passed in conditions.items():
            if passed:
                self.rules[key].configure(text_color="green")
                score += 1
            else:
                self.rules[key].configure(text_color="red")

        if len(password) >= 12:
            score += 1

        strength, color = self.get_strength(score)
        self.strength_label.configure(text=f"Strength: {strength}", text_color=color)

    def get_strength(self, score):
        if score <= 1:
            return "Very Weak", "red"
        elif score == 2:
            return "Weak", "orange"
        elif score in (3, 4):
            return "Medium", "yellow"
        elif score == 5:
            return "Strong", "lightgreen"
        else:
            return "Very Strong", "green"


if __name__ == "__main__":
    app = PasswordStrengthApp()
    app.mainloop()
