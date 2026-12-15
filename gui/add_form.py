import tkinter as tk

class Form(tk.Frame):
    def __init__(self, parent, on_submit: function):
        super().__init__(parent)
        self.on_submit = on_submit
        self.ENTRY_WIDTH = 15

        # term
        self.term_lbl = tk.Label(self, text='Term:')
        self.term_entry = tk.Entry(self, width=self.ENTRY_WIDTH)

        # definition
        self.definition_lbl = tk.Label(self, text='Definition:')
        self.definition_entry = tk.Entry(self, width=self.ENTRY_WIDTH)

        # context sentence
        self.context_sentence_lbl = tk.Label(self, text='Original Sentence:')
        self.context_sentence_entry = tk.Entry(self, width=self.ENTRY_WIDTH)

        # source type
        self.source_type_lbl = tk.Label(self, text='Source Type:')
        self.st_var = tk.StringVar()
        self.st_var.set("article")
        self.source_type_article = tk.Radiobutton(self, text='Article', variable=self.st_var, value='article')
        self.source_type_book = tk.Radiobutton(self, text='Book', variable=self.st_var, value='book')
        self.source_type_paper = tk.Radiobutton(self, text='Paper', variable=self.st_var, value='paper')
        self.source_type_website = tk.Radiobutton(self, text='Website', variable=self.st_var, value='website')
        self.source_type_other = tk.Radiobutton(self, text='Other', variable=self.st_var, value='other')

        # source title
        self.source_title_lbl = tk.Label(self, text='Source Title:')
        self.source_title_entry = tk.Entry(self, width=self.ENTRY_WIDTH)

        # source location
        self.source_location_lbl = tk.Label(self, text='Source Location:')
        self.source_location_entry = tk.Entry(self, width=self.ENTRY_WIDTH)

        # add button
        self.add_btn = tk.Button(self, text='Add', command=self.send_form_data)

        # GRID

        self.term_lbl.grid(row=0, column=0, sticky='w') 
        self.term_entry.grid(row=0, column=1, sticky='w')

        self.definition_lbl.grid(row=1, column=0, sticky='w')
        self.definition_entry.grid(row=1, column=1, sticky='w')

        self.context_sentence_lbl.grid(row=2, column=0, sticky='w')
        self.context_sentence_entry.grid(row=2, column=1, sticky='w')

        self.source_title_lbl.grid(row=3, column=0, sticky='w')
        self.source_title_entry.grid(row=3, column=1, sticky='w')

        self.source_type_lbl.grid(row=4, column=0, sticky='w')
        self.source_type_article.grid(row=5, column=0, sticky='w')
        self.source_type_book.grid(row=5, column=1, sticky='w')
        self.source_type_paper.grid(row=6, column=0, sticky='w')
        self.source_type_website.grid(row=6, column=1, sticky='w')
        self.source_type_other.grid(row=7, column=0, sticky='w')

        self.source_location_lbl.grid(row=8, column=0, sticky='w')
        self.source_location_entry.grid(row=8, column=1, sticky='w')

        self.add_btn.grid(row=9, column=0, columnspan=2)

    def send_form_data(self):
        term = self.term_entry.get()
        definition = self.definition_entry.get()
        og_sentence = self.context_sentence_entry.get()
        source_type = self.st_var.get()
        source_title = self.source_title_entry.get()
        source_loc = self.source_location_entry.get()

        self.on_submit({"term": term, "definition": definition, "context_sentence": og_sentence, "source_type": source_type, "source_title": source_title ,"source_location": source_loc})

        self.term_entry.delete(0, tk.END)
        self.definition_entry.delete(0, tk.END)
        self.context_sentence_entry.delete(0, tk.END)
        self.source_title_entry.delete(0, tk.END)
        self.source_location_entry.delete(0, tk.END)

    