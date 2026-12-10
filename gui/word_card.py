import tkinter as tk

class WordCard(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent)

        self.columnconfigure(0, weight=1)

        self.term = tk.Label(self, text="Practice Term for Testing")
        self.edit = tk.Button(self, text="Edit")
        self.delete = tk.Button(self, text="Delete")

        self.term.grid(row=0, column=0, sticky="ew")
        self.edit.grid(row=1, column=0, sticky="w")
        self.delete.grid(row=1, column=1, sticky="w")