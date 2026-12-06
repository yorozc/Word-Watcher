from tkinter import ttk
import tkinter as tk
from gui.word_card import WordCard

# display is parent frame
# word-card is inner layer plastered on parent frame
# word-card contains child widgets to display information in word-card

class Display(ttk.Frame):
    def __init__(self, parent, words: list, on_search: function, on_filter_change: function, on_delete: function):
        super().__init__(parent)
        self.rowconfigure(0, weight=1)
        self.columnconfigure(0, weight=1)

        self.words = words
        self.on_search = on_search
        self.on_filter_change = on_filter_change
        self.on_delete = on_delete

        # canvas to display frame that holds cards
        self.word_card_holder = tk.Canvas(self, bg="white")

        #frame that holds individual cards (parent of WordCard)
        self.card_container = tk.Frame(self.word_card_holder, bg="white")
        self.card_container.columnconfigure(0, weight=1)

        self.word_card_holder.create_window(0, 0, window=self.card_container, anchor="nw")

        self.word_card1 = WordCard(self.card_container)
        self.word_card2 = WordCard(self.card_container)
        self.word_card3 = WordCard(self.card_container)
        self.word_card4 = WordCard(self.card_container) 

        # GRID ELEMENTS
        self.word_card_holder.grid(row=0, column=0, sticky="nsew")
        self.word_card1.grid(row=0, column=0, sticky="ew")
        self.word_card2.grid(row=1, column=0)
        self.word_card3.grid(row=2, column=0)
        self.word_card4.grid(row=3, column=0)

    # def render_words(self):
    #     prac_word = self.words[0]

    #     print(prac_word)
    #     word_lbl = tk.Label(self, text=prac_word[0])

    #     word_lbl.grid(row=0, column=0)