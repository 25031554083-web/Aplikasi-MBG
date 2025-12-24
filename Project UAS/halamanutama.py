import ttkbootstrap as tb
from ttkbootstrap.constants import *

class HalamanUtama(tb.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        # Judul
        tb.Label(
            self,
            text="APLIKASI MBG",
            font=("Segoe UI", 28, "bold"),
            bootstyle=PRIMARY
        ).pack(pady=(40, 5))

        tb.Label(
            self,
            text="Dashboard Utama",
            font=("Segoe UI", 13),
            bootstyle=SECONDARY
        ).pack(pady=(0, 40))

        # Button Pilihan
        tb.Button(
            self,
            text="📅  Kalender",
            width=35,
            padding=15,
            bootstyle=PRIMARY,
            command=lambda: self.controller.slide_to("kalender")
        ).pack(pady=12)

        tb.Button(
            self,
            text="🍱  Menu MBG",
            width=35,
            padding=15,
            bootstyle=SUCCESS,
            command=lambda: self.controller.slide_to("menu")
        ).pack(pady=12)

        tb.Button(
            self,
            text="📊  Data MBG",
            width=35,
            padding=15,
            bootstyle=INFO,
            command=lambda: self.controller.slide_to("data")
        ).pack(pady=12)

        tb.Button(
            self,
            text="🚪  Logout",
            width=35,
            padding=15,
            bootstyle=DANGER,
            command=lambda: self.controller.slide_to("login", reverse=True)
        ).pack(pady=(30, 10))

        tb.Label(
            self,
            text="© 2025 Aplikasi MBG",
            font=("Segoe UI", 9),
            bootstyle=SECONDARY
        ).pack(side=BOTTOM, pady=15)

    def show_info(self):
        tb.Messagebox.show_info(
            title="Info",
            message="Fitur kalender belum tersedia"
        )
