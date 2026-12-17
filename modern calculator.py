import customtkinter as ctk

# System settings & aesthetics
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")


class CalculatorApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # Window configuration
        self.title("Modern Calculator")
        self.geometry("320x520")
        self.resizable(False, False)

        # Tracking the current mathematical expression
        self.expression = ""

        # Configure grid columns for equal button sizing
        for col in range(4):
            self.grid_columnconfigure(col, weight=1)

        # --- 1. Top Bar (Theme Toggle & History) ---
        self.theme_switch = ctk.CTkSwitch(
            self,
            text="Light Mode",
            font=("Arial", 12),
            command=self.toggle_theme,
        )
        self.theme_switch.grid(row=0, column=0, columnspan=4, padx=20, pady=(12, 0), sticky="w")

        self.history_label = ctk.CTkLabel(
            self,
            text="",
            font=("Arial", 14),
            text_color="gray",
            anchor="e",
        )
        self.history_label.grid(row=1, column=0, columnspan=4, padx=22, pady=(4, 0), sticky="ew")

        # --- 2. Display Screen ---
        self.display = ctk.CTkEntry(
            self,
            font=("Arial", 32),
            height=68,
            justify="right",
            corner_radius=12,
        )
        self.display.grid(row=2, column=0, columnspan=4, padx=16, pady=(4, 14), sticky="ew")
        self.update_display("0")

        # --- 3. Buttons Layout ---
        buttons = [
            # (text, row, col, colspan, bg_color, hover_color, text_color)
            ("C", 3, 0, 1, "#ff8a75", "#ff6b52", "#ffffff"),
            ("(", 3, 1, 1, "#3b3b3b", "#4f4f4f", "#ffffff"),
            (")", 3, 2, 1, "#3b3b3b", "#4f4f4f", "#ffffff"),
            ("/", 3, 3, 1, "#1ac6ff", "#00a3d9", "#ffffff"),

            ("7", 4, 0, 1, "#3b3b3b", "#4f4f4f", "#ffffff"),
            ("8", 4, 1, 1, "#3b3b3b", "#4f4f4f", "#ffffff"),
            ("9", 4, 2, 1, "#3b3b3b", "#4f4f4f", "#ffffff"),
            ("*", 4, 3, 1, "#1ac6ff", "#00a3d9", "#ffffff"),

            ("4", 5, 0, 1, "#3b3b3b", "#4f4f4f", "#ffffff"),
            ("5", 5, 1, 1, "#3b3b3b", "#4f4f4f", "#ffffff"),
            ("6", 5, 2, 1, "#3b3b3b", "#4f4f4f", "#ffffff"),
            ("-", 5, 3, 1, "#1ac6ff", "#00a3d9", "#ffffff"),

            ("1", 6, 0, 1, "#3b3b3b", "#4f4f4f", "#ffffff"),
            ("2", 6, 1, 1, "#3b3b3b", "#4f4f4f", "#ffffff"),
            ("3", 6, 2, 1, "#3b3b3b", "#4f4f4f", "#ffffff"),
            ("+", 6, 3, 1, "#1ac6ff", "#00a3d9", "#ffffff"),

            ("0", 7, 0, 1, "#3b3b3b", "#4f4f4f", "#ffffff"),
            (".", 7, 1, 1, "#3b3b3b", "#4f4f4f", "#ffffff"),
            ("=", 7, 2, 2, "#1ac6ff", "#00a3d9", "#ffffff"),
        ]

        for (text, row, col, colspan, bg, hover, fg) in buttons:
            btn = ctk.CTkButton(
                self,
                text=text,
                font=("Arial", 20, "bold"),
                height=58,
                corner_radius=20,
                fg_color=bg,
                hover_color=hover,
                text_color=fg,
                command=lambda t=text: self.on_button_click(t),
            )
            btn.grid(
                row=row,
                column=col,
                columnspan=colspan,
                padx=6,
                pady=6,
                sticky="nsew",
            )

        # --- 4. Enable Keyboard Controls ---
        self.bind_keys()

    def update_display(self, value):
        """Safely updates the read-only display box."""
        self.display.configure(state="normal")
        self.display.delete(0, "end")
        self.display.insert(0, value)
        self.display.configure(state="readonly")

    def toggle_theme(self):
        """Switches between Light and Dark appearance modes."""
        if self.theme_switch.get() == 1:
            ctk.set_appearance_mode("Light")
        else:
            ctk.set_appearance_mode("Dark")

    def on_button_click(self, char):
        if char == "C":
            self.clear_display()
        elif char == "=":
            self.calculate_result()
        else:
            if self.expression == "Error":
                self.expression = ""
            self.expression += str(char)
            self.update_display(self.expression)

    def clear_display(self):
        self.expression = ""
        self.history_label.configure(text="")
        self.update_display("0")

    def delete_last(self):
        if self.expression == "Error":
            self.clear_display()
            return
        self.expression = self.expression[:-1]
        self.update_display(self.expression if self.expression else "0")

    def calculate_result(self):
        if not self.expression:
            return
        try:
            # Show the equation in the history label above
            self.history_label.configure(text=f"{self.expression} =")
            result = eval(self.expression)

            # Remove trailing .0 for clean whole numbers
            if isinstance(result, float) and result.is_integer():
                result = int(result)

            self.expression = str(result)
            self.update_display(self.expression)
        except Exception:
            self.expression = "Error"
            self.update_display("Error")

    def bind_keys(self):
        """Binds physical keyboard keys to calculator actions."""
        for key in "0123456789+-*/().":
            self.bind(key, lambda event, k=key: self.on_button_click(k))

        self.bind("<Return>", lambda event: self.calculate_result())
        self.bind("<KP_Enter>", lambda event: self.calculate_result())
        self.bind("<BackSpace>", lambda event: self.delete_last())
        self.bind("<Escape>", lambda event: self.clear_display())
        self.bind("c", lambda event: self.clear_display())
        self.bind("C", lambda event: self.clear_display())


if __name__ == "__main__":
    app = CalculatorApp()
    app.mainloop()
