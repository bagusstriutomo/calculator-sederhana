import tkinter as tk
from datetime import datetime


class CalculatorClockApp:
    def __init__(self, master: tk.Tk) -> None:
        self.master = master
        self.master.title("Kalkulator Sederhana + Jam Digital")
        self.master.resizable(False, False)

        self._current_expression = ""

        self._build_ui()
        self._update_clock()

    def _build_ui(self) -> None:
        container = tk.Frame(self.master, padx=10, pady=10, bg="#1f2933")
        container.pack(fill="both", expand=True)

        # Display kalkulator
        self.display_var = tk.StringVar(value="0")
        display = tk.Entry(
            container,
            textvariable=self.display_var,
            font=("Segoe UI", 20),
            justify="right",
            bd=0,
            relief="flat",
            bg="#111827",
            fg="#f9fafb",
            insertbackground="#f9fafb",
        )
        display.grid(row=0, column=0, columnspan=4, sticky="nsew", pady=(0, 10))

        # Label jam digital
        self.clock_var = tk.StringVar(value="00:00:00")
        clock_label = tk.Label(
            container,
            textvariable=self.clock_var,
            font=("Segoe UI", 14),
            bg="#1f2933",
            fg="#e5e7eb",
        )
        clock_label.grid(row=1, column=0, columnspan=4, sticky="e", pady=(0, 10))

        # Konfigurasi grid
        for i in range(4):
            container.columnconfigure(i, weight=1, uniform="col")
        for i in range(2, 7):
            container.rowconfigure(i, weight=1, uniform="row")

        # Tombol-tombol kalkulator
        buttons = [
            ("7", 2, 0),
            ("8", 2, 1),
            ("9", 2, 2),
            ("/", 2, 3),
            ("4", 3, 0),
            ("5", 3, 1),
            ("6", 3, 2),
            ("*", 3, 3),
            ("1", 4, 0),
            ("2", 4, 1),
            ("3", 4, 2),
            ("-", 4, 3),
            ("0", 5, 0),
            (".", 5, 1),
            ("C", 5, 2),
            ("+", 5, 3),
            ("=", 6, 0, 4),
        ]

        for btn in buttons:
            text, row, col = btn[0], btn[1], btn[2]
            colspan = btn[3] if len(btn) > 3 else 1

            cmd = self._on_equal if text == "=" else (
                self._on_clear if text == "C" else lambda t=text: self._on_append(t)
            )

            bg_color = "#374151"
            fg_color = "#f9fafb"

            if text in {"+", "-", "*", "/"}:
                bg_color = "#4b5563"
            if text == "C":
                bg_color = "#b91c1c"
            if text == "=":
                bg_color = "#16a34a"

            btn_widget = tk.Button(
                container,
                text=text,
                command=cmd,
                font=("Segoe UI", 14),
                bd=0,
                relief="flat",
                bg=bg_color,
                fg=fg_color,
                activebackground="#6b7280",
                activeforeground="#f9fafb",
                padx=5,
                pady=5,
            )
            btn_widget.grid(row=row, column=col, columnspan=colspan, sticky="nsew", padx=3, pady=3)

    def _on_append(self, char: str) -> None:
        if self.display_var.get() == "0" and char not in (".", "+", "-", "*", "/"):
            self._current_expression = char
        else:
            self._current_expression += char
        self.display_var.set(self._current_expression)

    def _on_clear(self) -> None:
        self._current_expression = ""
        self.display_var.set("0")

    def _on_equal(self) -> None:
        if not self._current_expression:
            return
        try:
            result = eval(self._current_expression, {"__builtins__": None}, {})
            self._current_expression = str(result)
            self.display_var.set(self._current_expression)
        except Exception:
            self.display_var.set("Error")
            self._current_expression = ""

    def _update_clock(self) -> None:
        now = datetime.now().strftime("%H:%M:%S")
        self.clock_var.set(now)
        self.master.after(1000, self._update_clock)


def main() -> None:
    root = tk.Tk()
    app = CalculatorClockApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
