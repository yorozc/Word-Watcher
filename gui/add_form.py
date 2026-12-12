import tkinter as tk

class Form(tk.Frame):
    def __init__(self, parent, on_submit: function):
        super().__init__(parent)
        self.on_submit = on_submit

    def send_form_data(self):
        pass

    