from tkinter import ttk
import tkinter as tk

# display is parent frame
# word-card is inner layer plastered on parent frame
# word-card contains child widgets to display information in word-card

class Display(ttk.Frame):
    def __init__(self, parent, words: list, on_search: function, on_filter_change: function, on_delete: function):
        super().__init__(parent)
        self.words = words
        self.on_search = on_search
        self.on_filter_change = on_filter_change
        self.on_delete = on_delete

    def render_words(self):
        prac_word = self.words[0]

        print(prac_word)
        word_lbl = tk.Label(self, text=prac_word[0])

        word_lbl.grid(row=0, column=0)