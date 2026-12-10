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

        self.geometry("1200x600")
        self.resizable(True, True)
        self.title("Word-Watcher")

        # configure rows and columns
        self.rowconfigure(0, weight=0)
        self.rowconfigure(1, weight=1)
        self.columnconfigure(0, weight=1)
        self.columnconfigure(1, weight=1)


        # WIDGET INSTANCES
        WIDGET_PADDING_X = 20
        self.search_bar = SearchBar(self)

        # filter
        self.filter = Filter(self, on_filter=self.handle_filter)
        self.filter.return_option()

        self.display = Display(self, words, on_search=self.handle_search, on_filter_change=self.handle_filter, on_delete=self.handle_delete)

        self.input = Input(self, on_submit=self.receive_input)

        # PLACING FRAMES ON ROOT
        # search bar & filter dropdown next to each other
        self.search_bar.grid(row=0, column=0, sticky='w', padx=(WIDGET_PADDING_X, 0))
        self.filter.grid(row=0, column=1, sticky="e", padx=(0, WIDGET_PADDING_X))

        # self.display.render_words()
        self.display.grid(row=1, column=0, columnspan=2, sticky='nsew', padx=WIDGET_PADDING_X, pady=(0, 20))

        # default state
        self.display.render_words()

    # receive from input's callback (on_submit)
    def receive_input(self):
        pass

    # DISPLAY methods
    def handle_search(self, keyword: str):
        pass

    def handle_filter(self, filter_val: str):
        print(filter_val)

    def handle_delete(self, term: str):
        pass

