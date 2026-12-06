import tkinter as tk

class WordCard(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent)

        self.columnconfigure(0, weight=1)

        self.term = tk.Label(self, text="Practice Term for Testing")

        self.term.grid(row=0, column=0, sticky="ew")