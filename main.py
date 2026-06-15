import customtkinter as ctk
from converter import Converter
from units import (
    length_units, weight_units, temperature_units, volume_units,
    speed_units, area_units, time_units, data_units
)

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

CATEGORIES = {
    "Length":      ("📏", length_units),
    "Weight":      ("⚖️",  weight_units),
    "Temperature": ("🌡️",  temperature_units),
    "Volume":      ("🧪", volume_units),
    "Speed":       ("🚀", speed_units),
    "Area":        ("📐", area_units),
    "Time":        ("⏱️",  time_units),
    "Data":        ("💾", data_units),
}


class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Unit Converter")
        self.geometry("780x460")
        self.resizable(False, False)
        self.current_category = list(CATEGORIES.keys())[0]
        self._build_sidebar()
        self._build_main()
        self._load_category(self.current_category)

    def _build_sidebar(self):
        self.sidebar = ctk.CTkFrame(self, width=160, corner_radius=0)
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        ctk.CTkLabel(
            self.sidebar, text="Categories",
            font=ctk.CTkFont(size=14, weight="bold")
        ).pack(pady=(22, 12), padx=12)

        self.cat_buttons = {}
        for cat, (icon, _) in CATEGORIES.items():
            btn = ctk.CTkButton(
                self.sidebar,
                text=f"  {icon}  {cat}",
                width=140, height=40,
                anchor="w",
                fg_color="transparent",
                font=ctk.CTkFont(size=15),
                command=lambda c=cat: self._load_category(c)
            )
            btn.pack(pady=3, padx=10)
            self.cat_buttons[cat] = btn

    def _build_main(self):
        self.main = ctk.CTkFrame(self, fg_color="transparent")
        self.main.pack(side="left", fill="both", expand=True, padx=30, pady=30)

        # Title
        header = ctk.CTkFrame(self.main, fg_color="transparent")
        header.pack(fill="x", pady=(0, 28))
        self.icon_label = ctk.CTkLabel(header, text="", font=ctk.CTkFont(size=36))
        self.icon_label.pack(side="left", padx=(0, 10))
        self.cat_label = ctk.CTkLabel(header, text="", font=ctk.CTkFont(size=24, weight="bold"))
        self.cat_label.pack(side="left")

        # Left + swap + right in one row
        converter_row = ctk.CTkFrame(self.main, fg_color="transparent")
        converter_row.pack(fill="x")

        # FROM column
        from_col = ctk.CTkFrame(converter_row, fg_color="transparent")
        from_col.pack(side="left", expand=True, fill="x")
        ctk.CTkLabel(from_col, text="From", font=ctk.CTkFont(size=13), text_color="gray").pack(anchor="w")
        self.from_entry = ctk.CTkEntry(from_col, height=44, font=ctk.CTkFont(size=18), placeholder_text="Value")
        self.from_entry.pack(fill="x", pady=(4, 6))
        self.from_menu = ctk.CTkOptionMenu(from_col, height=36, font=ctk.CTkFont(size=13), command=self._on_change)
        self.from_menu.pack(fill="x")

        # SWAP button column
        swap_col = ctk.CTkFrame(converter_row, fg_color="transparent")
        swap_col.pack(side="left", padx=14, pady=(18, 0))
        ctk.CTkButton(
            swap_col, text="⇄", width=44, height=44,
            font=ctk.CTkFont(size=22),
            fg_color="transparent", border_width=1,
            command=self._swap
        ).pack()

        # TO column
        to_col = ctk.CTkFrame(converter_row, fg_color="transparent")
        to_col.pack(side="left", expand=True, fill="x")
        ctk.CTkLabel(to_col, text="To", font=ctk.CTkFont(size=13), text_color="gray").pack(anchor="w")
        self.to_entry = ctk.CTkEntry(to_col, height=44, font=ctk.CTkFont(size=18), placeholder_text="Result", state="disabled")
        self.to_entry.pack(fill="x", pady=(4, 6))
        self.to_menu = ctk.CTkOptionMenu(to_col, height=36, font=ctk.CTkFont(size=13), command=self._on_change)
        self.to_menu.pack(fill="x")

        # Convert button
        ctk.CTkButton(
            self.main, text="Convert", height=42,
            font=ctk.CTkFont(size=15, weight="bold"),
            command=self._convert
        ).pack(fill="x", pady=(24, 0))

        # Result + error
        self.result_label = ctk.CTkLabel(self.main, text="", font=ctk.CTkFont(size=15))
        self.result_label.pack(pady=(14, 0))
        self.error_label = ctk.CTkLabel(self.main, text="", font=ctk.CTkFont(size=13), text_color="#e05555")
        self.error_label.pack()

        self.from_entry.bind("<Return>", lambda e: self._convert())

    def _load_category(self, category):
        self.current_category = category
        icon, units = CATEGORIES[category]
        self.cat_label.configure(text=category)
        self.icon_label.configure(text=icon)
        self.result_label.configure(text="")
        self.error_label.configure(text="")

        for cat, btn in self.cat_buttons.items():
            btn.configure(fg_color=("gray75", "gray30") if cat == category else "transparent")

        self.from_menu.configure(values=units)
        self.to_menu.configure(values=units)
        self.from_menu.set(units[0])
        self.to_menu.set(units[1] if len(units) > 1 else units[0])

        self.from_entry.delete(0, "end")
        self.to_entry.configure(state="normal")
        self.to_entry.delete(0, "end")
        self.to_entry.configure(state="disabled")

    def _convert(self):
        self.error_label.configure(text="")
        self.result_label.configure(text="")

        raw = self.from_entry.get().strip()
        if not raw:
            self.error_label.configure(text="Please enter a value.")
            return
        try:
            value = float(raw)
        except ValueError:
            self.error_label.configure(text="Value must be a number.")
            return

        from_unit = self.from_menu.get()
        to_unit = self.to_menu.get()

        try:
            result = Converter(from_unit, to_unit, value).run()
        except Exception as e:
            self.error_label.configure(text=str(e))
            return

        formatted = f"{result:,.6g}"
        self.to_entry.configure(state="normal")
        self.to_entry.delete(0, "end")
        self.to_entry.insert(0, formatted)
        self.to_entry.configure(state="disabled")
        self.result_label.configure(text=f"{value:,g} {from_unit}  =  {formatted} {to_unit}")

    def _swap(self):
        f, t = self.from_menu.get(), self.to_menu.get()
        self.from_menu.set(t)
        self.to_menu.set(f)
        self._convert()

    def _on_change(self, _=None):
        if self.from_entry.get().strip():
            self._convert()


if __name__ == "__main__":
    App().mainloop()