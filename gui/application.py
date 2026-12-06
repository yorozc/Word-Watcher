import tkinter as tk 
from gui.display import Display
from gui.input import Input
from gui.search_bar import SearchBar
from gui.filter import Filter
from database.db_manager import DBManager


class Application(tk.Tk):
    def __init__(self):
        super().__init__()
        self.db_m = DBManager()
        words = self.db_m.get_all_words()

        self.geometry("900x500")
        self.resizable(False, False)
        self.title("Word-Watcher")

        # configure rows and columns
        self.rowconfigure(0, weight=0)
        self.rowconfigure(1, weight=0)
        self.rowconfigure(2, weight=1)
        self.columnconfigure(0, weight=2)
        self.columnconfigure(1, weight=1)
        self.columnconfigure(2, weight=1)
        self.columnconfigure(3, weight=2)

        # WIDGET INSTANCESi
        self.search_bar = SearchBar(self)
        self.filter = Filter(self)

        self.display = Display(self, words, on_search=self.handle_search, on_filter_change=self.handle_filter, on_delete=self.handle_delete)

        self.input = Input(self, on_submit=self.receive_input)

        # PLACING FRAMES ON ROOT
        # search bar & filter dropdown next to each other
        self.search_bar.grid(row=1, column=1, sticky='ew', pady=10)
        self.filter.grid(row=1, column=2, sticky="e", pady=10)

        # self.display.render_words()
        self.display.grid(row=2, column=1, columnspan=2, sticky="nsew", pady=(10, 20))

    # receive from input's callback (on_submit)
    def receive_input(self):
        pass

    # DISPLAY methods
    def handle_search(self, keyword: str):
        pass

    def handle_filter(self, filter: str):
        pass

    def handle_delete(self, term: str):
        pass

