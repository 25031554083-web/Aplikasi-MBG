import ttkbootstrap as tb
from ttkbootstrap.constants import *
from tkinter import messagebox


class MenuMBG(tb.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        tb.Label(
            self,
            text="MENU MBG",
            font=("Segoe UI", 22, "bold")
        ).pack(pady=20)

        menu_frame = tb.Frame(self)
        menu_frame.pack(padx=40, pady=10, fill=X)

        self.menu = {
            "Karbohidrat": [
                "Nasi Putih", "Nasi Merah", "Kentang Rebus",
                "Roti Gandum", "Makaroni Rebus",
                "Nasi Uduk", "Bubur Nasi", "Singkong Rebus",
                "Spageti Gandum"
            ],
            "Protein": [
                "Ayam Goreng", "Telur Dadar Gulung", "Ikan Kembung Bakar",
                "Daging Sapi", "Udang Asam Manis", "Ayam Filet Panggang",
                "Telur Rebus", "Suwir Ayam", "Ikan Nila Bakar",
                "Bolognese Sapi"
            ],
            "Sayur": [
                "Tumis Buncis & Wortel", "Sup Bayam & Jagung",
                "Tumis Kangkung", "Selada & Tomat",
                "Capcay Kuah", "Brokoli & Wortel",
                "Tumis Labu Siam", "Caesim",
                "Tumis Daun Singkong", "Salad Timun"
            ]
        }

        # simpan var per kategori
        self.vars = {
            "Karbohidrat": [],
            "Protein": [],
            "Sayur": []
        }

        for col, (kategori, items) in enumerate(self.menu.items()):
            col_frame = tb.Frame(menu_frame)
            col_frame.grid(row=0, column=col, padx=20, sticky=N)

            tb.Label(
                col_frame,
                text=kategori,
                font=("Segoe UI", 12, "bold")
            ).pack(anchor=W, pady=5)

            for item in items:
                var = tb.BooleanVar()

                # batasi hanya 1 pilihan per kategori
                def on_select(v=var, k=kategori):
                    if v.get():
                        for _, other in self.vars[k]:
                            if other is not v:
                                other.set(False)

                var.trace_add("write", lambda *_,
                              v=var, k=kategori: on_select(v, k))

                self.vars[kategori].append((item, var))

                tb.Checkbutton(
                    col_frame,
                    text=item,
                    variable=var,
                    bootstyle="secondary"
                ).pack(anchor=W)

        self.info_label = tb.Label(self, text="Belum ada menu dipilih")
        self.info_label.pack(pady=15)

        tb.Button(
            self,
            text="Simpan Pilihan",
            bootstyle=SUCCESS,
            width=25,
            command=self.simpan_menu
        ).pack(pady=5)

    def simpan_menu(self):
        tanggal = self.controller.tanggal_dipilih

        if not tanggal:
            messagebox.showwarning(
                "Tanggal",
                "Pilih tanggal dari kalender terlebih dahulu"
            )
            return

        hasil = {}

        for kategori, items in self.vars.items():
            dipilih = [menu for menu, var in items if var.get()]
            if len(dipilih) != 1:
                messagebox.showwarning(
                    "Menu Tidak Lengkap",
                    f"Pilih tepat 1 menu untuk {kategori}"
                )
                return
            hasil[kategori] = dipilih[0]

        # simpan data 
        for menu in hasil.values():
            self.controller.data_menu_terpilih.append(
                (tanggal, menu)
            )

        self.info_label.config(
            text=f"Menu lengkap tersimpan untuk {tanggal}"
        )

        # reset checklist
        for items in self.vars.values():
            for _, var in items:
                var.set(False)

        self.controller.slide_to("data")
