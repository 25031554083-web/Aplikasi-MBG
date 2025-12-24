import ttkbootstrap as tb
from ttkbootstrap.constants import *

class DataMBG(tb.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        tb.Label(
            self,
            text="DATA MBG",
            font=("Segoe UI", 22, "bold")
        ).pack(pady=20)

        self.tree = tb.Treeview(
            self,
            columns=("tanggal", "menu"),
            show="headings",
            bootstyle="info",
            height=10
        )

        self.tree.heading("tanggal", text="Tanggal")
        self.tree.heading("menu", text="Menu")

        self.tree.column("tanggal", width=120, anchor=CENTER)
        self.tree.column("menu", width=400)

        self.tree.pack(padx=30, pady=20, fill=X)

        tb.Button(
            self,
            text="Kembali ke Halaman",
            bootstyle="secondary",
            width=20,
            command=lambda: controller.slide_to("halamanutama", reverse=True)
        ).pack(pady=10)

    def refresh_data(self):
        self.tree.delete(*self.tree.get_children())

        for tanggal, menu in self.controller.data_menu_terpilih:
            self.tree.insert("", END, values=(tanggal, menu))
