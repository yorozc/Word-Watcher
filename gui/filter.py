import tkinter as tk
from tkinter import ttk

class Filter(tk.Frame):
    def __init__(self, parent, on_filter: function):
        super().__init__(parent)
        self.on_filter = on_filter
        self.filters = ["Alphabet", "Type", "Title", "Date"]

        # create optionmenu
        self.var = tk.StringVar(self)

        self.filter_option = ttk.OptionMenu(self, self.var, self.filters[3], *self.filters, command=self.return_option)
        self.filter_option.config(width=8)

        self.filter_option.grid(row=0, column=0, sticky="nsew")

    def return_option(self, *args):
        self.on_filter(self.var.get())