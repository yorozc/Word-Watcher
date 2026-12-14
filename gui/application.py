import tkinter as tk 
from tkinter import messagebox
from gui.display import Display
from gui.search_bar import SearchBar
from gui.filter import Filter
from gui.add_form import Form
from gui.edit_window import EditWindow
from database.db_manager import DBManager
from classes.word import Word

class Application(tk.Tk):
    def __init__(self):
        super().__init__()
        self.db_m = DBManager()
        self.words = self.db_m.sort_by_date()

        self.geometry("1250x600")
        self.resizable(True, True)
        self.title("Word Watcher")

        # configure rows and columns
        self.rowconfigure(0, weight=0)
        self.rowconfigure(1, weight=1)
        self.columnconfigure(0, weight=4)
        self.columnconfigure(1, weight=4)
        self.columnconfigure(2, weight=1) # add word form


        # WIDGET INSTANCES
        WIDGET_PADDING_X = 20
        self.search_bar = SearchBar(self, on_search=self.handle_search)

        # filter
        self.filter = Filter(self, on_filter=self.handle_filter)

        self.display = Display(self, on_delete=self.handle_delete, on_edit=self.handle_edit)

        self.add_form = Form(self, on_submit=self.receive_input)

        # PLACING FRAMES ON ROOT
        # search bar & filter dropdown next to each other
        self.search_bar.grid(row=0, column=0, sticky='nw', padx=(WIDGET_PADDING_X, 0), pady=10)
        self.filter.grid(row=0, column=1, sticky="ne", padx=0, pady=10)

        # self.display.render_words()
        self.display.grid(row=1, column=0, columnspan=2, sticky='nsew', padx=(WIDGET_PADDING_X,0), pady=(0, 10))

        # default state
        self.display.render_words(words=self.words)

        self.add_form.grid(row=0, column=2, rowspan=2, sticky='nw', padx=10,pady=10)

    # receive from add_forms's callback (on_submit)
    def receive_input(self, vals: dict):
        # TODO: add pop up menu showcasing error if any entry is missing
        try:
            self.db_m.add_word(vals)
            self.display.render_words(words=self.db_m.sort_by_date())
        except Exception as e:
            messagebox.showerror(title='Add Error', detail=f'{e}')

    # receive returned word from on_search callback
    # TODO: check if word exists in db or not via exception and message box
    def handle_search(self, keyword: str | None):
        keyword = keyword.strip()
        if isinstance(keyword, str) and keyword != "":
            word_data = self.db_m.get_word_name(keyword)
            if word_data:
                self.display.render_words(words=word_data)
                return
            else:
                # display word does not exist here
                messagebox.showerror(title='Search Error Message', detail='Word not found')

        self.display.render_words(words=self.db_m.sort_by_date())

    def handle_filter(self, filter_val: str):
        match filter_val:
            case "Alphabet":
                words_alpha = self.db_m.sort_by_alphabet()
                self.display.render_words(words_alpha)

            case "Type":
                words_type = self.db_m.sort_by_type()
                self.display.render_words(words_type) 

            case "Title":
                words_title = self.db_m.sort_by_title()
                self.display.render_words(words_title)

            case "Date":
                words_date = self.db_m.sort_by_date()
                self.display.render_words(words_date)

            case _:
                raise Exception("Invalid option")

    def handle_delete(self, term: str):
        self.db_m.del_word_name(term)
        self.display.render_words(self.db_m.sort_by_date())

    def handle_edit(self, word: Word):
        EditWindow(self, word=word, on_save=self.save_edited_word)

    def save_edited_word(self, old_word: Word, updated_word: Word):
        self.db_m.edit_word(old_word, updated_word)
        self.words = self.db_m.sort_by_date()
        self.display.render_words(words=self.words)


