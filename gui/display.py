from tkinter import ttk
import tkinter as tk
from classes.word import Word

# display is parent frame
# word-card is inner layer plastered on parent frame
# word-card contains child widgets to display information in word-card

class Display(ttk.Frame):
    def __init__(self, parent, on_delete):
        super().__init__(parent)
        self.on_delete = on_delete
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

        y_scroll = ttk.Scrollbar(self, orient="vertical", command=self.words_table.yview)
        y_scroll.grid(row=0, column=1, sticky="ns")

        x_scroll = ttk.Scrollbar(self, orient="horizontal", command=self.words_table.xview)
        x_scroll.grid(row=1, column=0, sticky="ew")

        self.words_table.configure(yscrollcommand=y_scroll.set, xscrollcommand=x_scroll.set)

        # Delete and Editing using tree and mouse clicks
        self.context_menu = tk.Menu(self.words_table, tearoff=0)
        self.context_menu.add_command(label="Delete", command=self.delete_word)
        self.context_menu.add_command(label="Edit", command=self.edit_word)

        self.words_table.bind("<Button-2>", self.show_context_menu)
        self.words_table.bind("<Control-Button-1>", self.show_context_menu)


        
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

    def show_context_menu(self, event):
        row_id = self.words_table.identify_row(event.y)
        if not row_id:
            return

        self.words_table.selection_set(row_id)
        self.words_table.focus(row_id)

        try:
            self.context_menu.tk_popup(event.x_root, event.y_root)
        finally:
            self.context_menu.grab_release()

    def delete_word(self):
        selected = self.words_table.selection()
        if not selected:
            return

        values = self.words_table.item(selected[0], "values")
        if values:
            term = values[0]
            self.on_delete(term)

    def edit_word(self):
        pass