from tkinter import ttk
import tkinter as tk
from classes.word import Word

# display is parent frame
# word-card is inner layer plastered on parent frame
# word-card contains child widgets to display information in word-card

class Display(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self.rowconfigure(0, weight=1)
        self.columnconfigure(0, weight=1)
        ttk.Style().theme_use('clam')

        # treeview testing
        self.words_table = ttk.Treeview(self, columns=('term', 'definition', 'context_sentence', 'source_type', 'source_title'), show='headings')
        self.words_table.heading('term', text='Term')
        self.words_table.heading('definition', text='Definition')
        self.words_table.heading('context_sentence', text='Original Sentence')
        self.words_table.heading('source_type', text='Type of Source')
        self.words_table.heading('source_title', text='Title')

        # changing sizing and look of columns
        self.words_table.column('term', width=120, stretch=False)
        self.words_table.column('definition', width=200, stretch=True)
        self.words_table.column('context_sentence', width=220, stretch=True)
        self.words_table.column('source_type', width=110, stretch=False)
        self.words_table.column('source_title', width=190, stretch=True) 
    
        self.words_table.grid(row=0, column=0, sticky="nsew")

    def render_words(self, words: list[Word] = None, word: Word = None):
        # clear table
        self.words_table.delete(*self.words_table.get_children())
        if words != None:
            # inserting values into treeview
            for word in words:
                self.words_table.insert(parent='', index=tk.END, values=(word.term, word.definition, word.context_sentence, word.source_type, word.source_title)) 

        elif word != None:
            # inserting singular value
            self.words_table.insert(parent='', index=tk.END, values=(word.term, word.definition, word.context_sentence, word.source_type, word.source_title)) 