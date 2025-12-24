import ttkbootstrap as tb
from ttkbootstrap.constants import *

from login import LoginFrame
from halamanutama import HalamanUtama
from kalender import Kalender
from menu import MenuMBG
from data import DataMBG

WIDTH = 650
HEIGHT = 550
ANIM_STEP = 25
ANIM_DELAY = 10


class App(tb.Window):
    def __init__(self):
        super().__init__(themename="solar")
        self.title("Aplikasi MBG")
        self.geometry(f"{WIDTH}x{HEIGHT}")
        self.resizable(False, False)

        # Data Menu
        self.tanggal_dipilih = None
        self.data_menu_terpilih = []


        self.animating = False

        self.container = tb.Frame(self)
        self.container.place(x=0, y=0, width=WIDTH, height=HEIGHT)

        # Registrasi
        self.frames = {
            "login": LoginFrame(self.container, self),
            "halamanutama": HalamanUtama(self.container, self),
            "kalender": Kalender(self.container, self),
            "menu": MenuMBG(self.container, self),
            "data": DataMBG(self.container, self),
        }

        self.current = self.frames["login"]
        self.current.place(x=0, y=0, width=WIDTH, height=HEIGHT)

    def slide_to(self, target, reverse=False):
        if self.animating or target not in self.frames:
            return

        self.animating = True
        new = self.frames[target]

        start_x = -WIDTH if reverse else WIDTH
        direction = 1 if reverse else -1

        new.place(x=start_x, y=0, width=WIDTH, height=HEIGHT)

        def animate():
            cur_x = self.current.winfo_x()
            new_x = new.winfo_x()

            if (not reverse and new_x <= 0) or (reverse and new_x >= 0):
                new.place(x=0, y=0)
                self.current.place_forget()
                self.current = new
                self.animating = False

                # refresh DataMBG jika dibuka
                if target == "data" and hasattr(new, "refresh_data"):
                    new.refresh_data()
                return

            self.current.place(x=cur_x + direction * ANIM_STEP, y=0)
            new.place(x=new_x + direction * ANIM_STEP, y=0)
            self.after(ANIM_DELAY, animate)

        animate()


if __name__ == "__main__":
    App().mainloop()
