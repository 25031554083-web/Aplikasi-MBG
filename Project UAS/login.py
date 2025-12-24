import ttkbootstrap as tb
from ttkbootstrap.constants import *
from tkinter import messagebox


class LoginFrame(tb.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, padding=50, width=400)
        self.pack_propagate(False)
        self.controller = controller

        tb.Label(
            self,
            text="FORM LOGIN",
            font=("Segoe UI", 16, "bold")
        ).pack(pady=(0, 20))

        tb.Label(self, text="Username").pack(anchor=W)
        self.entry_username = tb.Entry(self)
        self.entry_username.pack(fill=X, pady=10)

        tb.Label(self, text="Password").pack(anchor=W)
        self.entry_password = tb.Entry(self, show="*")
        self.entry_password.pack(fill=X, pady=10)

        self.remember_var = tb.BooleanVar()
        tb.Checkbutton(
            self,
            text="Ingat saya",
            variable=self.remember_var,
            bootstyle="info"
        ).pack(anchor=W, pady=10)

        btn_frame = tb.Frame(self)
        btn_frame.pack(pady=10)

        tb.Button(
            btn_frame,
            text="Login",
            bootstyle="success",
            width=12,
            command=lambda: self.login()
        ).pack(side=LEFT, padx=10)

        tb.Button(
            btn_frame,
            text="Keluar",
            bootstyle="danger",
            width=12,
            command=lambda: controller.destroy()
        ).pack(side=LEFT, padx=10)

    def login(self):
        if self.entry_username.get() == "admin" and self.entry_password.get() == "admin":
            messagebox.showinfo("Login", "Login berhasil ✅")
            self.controller.slide_to("halamanutama")
        else:
            messagebox.showerror(
                "Login",
                "Login gagal ❌\nUsername atau password salah"
            )
