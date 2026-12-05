from tkinter import ttk
import tkinter as tk

# display is parent frame
# word-card is inner layer plastered on parent frame
# word-card contains child widgets to display information in word-card

class Display(ttk.Frame):
    def __init__(self, parent, words: list, on_search: function, on_filter_change: function, on_delete: function):
        super().__init__(parent)
        self.words = words

    def render_words(self, list):
        pass