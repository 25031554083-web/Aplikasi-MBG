import ttkbootstrap as tb
from ttkbootstrap.constants import *
from ttkbootstrap.widgets import DateEntry
from datetime import datetime


class Kalender(tb.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        # Judul
        tb.Label(
            self,
            text="📅  KALENDER",
            font=("Segoe UI", 26, "bold"),
            bootstyle=PRIMARY
        ).pack(pady=(40, 30))

        # Data Entry
        date_frame = tb.Frame(self)
        date_frame.pack(pady=10)

        self.date_entry = DateEntry(
            date_frame,
            width=20,
            bootstyle=PRIMARY,
            dateformat="%d/%m/%Y"
        )
        self.date_entry.pack(side=LEFT, ipady=6)

        # Label Hasil
        self.result_label = tb.Label(
            self,
            text="Belum ada tanggal dipilih",
            font=("Segoe UI", 11),
            bootstyle=SECONDARY,
            wraplength=400,
            justify=LEFT
        )
        self.result_label.pack(pady=20)

        # Tombol tampilkan tanggal
        tb.Button(
            self,
            text="Lihat Isi Menu",
            width=20,
            padding=10,
            bootstyle=SUCCESS,
            command=self.proses_tanggal
        ).pack(pady=10)

        tb.Button(
            self,
            text="⬅ Kembali",
            width=20,
            padding=10,
            bootstyle=SECONDARY,
            command=lambda: controller.slide_to("halamanutama", reverse=True)
        ).pack(pady=10)

        self.date_entry.entry.bind("<KeyRelease>", self.cek_minggu)
        self.date_entry.entry.bind("<FocusOut>", self.cek_minggu)

    # Hari Minggu
    def cek_minggu(self, event=None):
        try:
            tanggal = datetime.strptime(
                self.date_entry.entry.get(), "%d/%m/%Y"
            )
            if tanggal.weekday() == 6:
                self.date_entry.entry.config(foreground="red")
            else:
                self.date_entry.entry.config(foreground="black")
        except:
            self.date_entry.entry.config(foreground="black")

    # Proses Tanggal
    def proses_tanggal(self):
        try:
            tanggal_str = self.date_entry.entry.get()
            tanggal = datetime.strptime(tanggal_str, "%d/%m/%Y")
        except:
            self.result_label.config(
                text="Format tanggal tidak valid",
                bootstyle=DANGER
            )
            return

        self.controller.tanggal_dipilih = tanggal_str

        # Minggu agar tidak ada menu
        if tanggal.weekday() == 6:
            self.result_label.config(
                text="Hari libur tidak ada MBG",
                bootstyle=DANGER
            )
            return

        # Senin-Jumat ada menu
        menu_hari_ini = [
            menu for tgl, menu in self.controller.data_menu_terpilih
            if tgl == tanggal_str
        ]

        if menu_hari_ini:
            teks = "Menu yang dipilih:\n• " + "\n• ".join(menu_hari_ini)
            self.result_label.config(
                text=teks,
                bootstyle=SUCCESS
            )
        else:
            self.result_label.config(
                text="Belum ada menu untuk tanggal ini",
                bootstyle=WARNING
            )

    def show_date(self):
        self.controller.slide_to("menumbg")
