import tkinter as tk
from tkinter import ttk

class SearchBar(ttk.Frame):
    def __init__(self, parent, on_search: function):
        super().__init__(parent)
        self.on_search = on_search
        self.search_entry = tk.Entry(self)
        self.search_btn = tk.Button(self, text='Search', command=self.return_word)
        self.search_entry.grid(row=0, column=0, sticky='nsew')
        self.search_btn.grid(row=0, column=1)

    def return_word(self, *args):
        self.on_search(self.search_entry.get())