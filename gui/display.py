from tkinter import ttk
import tkinter as tk
from classes.word import Word

# display is parent frame
# word-card is inner layer plastered on parent frame
# word-card contains child widgets to display information in word-card

class Display(ttk.Frame):
    def __init__(self, parent, on_delete, on_edit):
        super().__init__(parent)
        self.on_delete = on_delete
        self.on_edit = on_edit
        self._cell_viewer: tk.Entry | None = None
        self._words_by_iid: dict[str, Word] = {}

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

        # click specific cell to scroll with arrow keys
        self.words_table.bind("<ButtonRelease-1>", self.open_cell_viewer)
        self.words_table.bind("<Configure>", lambda _e: self.close_cell_viewer())

        # Delete and Editing using tree and mouse clicks
        self.context_menu = tk.Menu(self.words_table, tearoff=0)
        self.context_menu.add_command(label="Delete", command=self.delete_word)
        self.context_menu.add_command(label="Edit", command=self.edit_word)

        self.words_table.bind("<Button-2>", self.show_context_menu)
        self.words_table.bind("<Control-Button-1>", self.show_context_menu)

    def render_words(self, words: list[Word] = None, word: Word = None):
        self.close_cell_viewer()
        self.words_table.delete(*self.words_table.get_children())
        self._words_by_iid.clear()

        items = words if words is not None else ([word] if word is not None else [])
        for item in items:
            iid = self.words_table.insert(
                parent="",
                index=tk.END,
                values=(
                    item.term,
                    item.definition,
                    item.context_sentence,
                    item.source_type,
                    item.source_title,
                ),
            )
            self._words_by_iid[iid] = item


    def delete_word(self):
        selected = self.words_table.selection()
        if not selected:
            return

        values = self.words_table.item(selected[0], "values")
        if values:
            term = values[0]
            self.on_delete(term)

    def edit_word(self):
        self.close_cell_viewer()
        selected = self.words_table.selection()
        if not selected:
            return

        word_obj = self._words_by_iid.get(selected[0])
        if word_obj:
            self.on_edit(word_obj)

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

    def open_cell_viewer(self, event):
        self.close_cell_viewer()

        row_id = self.words_table.identify_row(event.y)
        col_id = self.words_table.identify_column(event.x)
        if not row_id or not col_id or col_id == "#0":
            return

        bbox = self.words_table.bbox(row_id, col_id)
        if not bbox:
            return

        col_index = int(col_id.lstrip("#")) - 1
        values = self.words_table.item(row_id, "values")
        if not values or col_index >= len(values):
            return

        x, y, width, height = bbox
        cell_text = str(values[col_index])

        entry = tk.Entry(
            self.words_table,
            relief="flat",
            borderwidth=0,
            highlightthickness=1,
            highlightbackground="#3B82F6",
            highlightcolor="#3B82F6",
            insertwidth=2,
        )
        entry.insert(0, cell_text)
        entry.place(x=x, y=y, width=width, height=height)

        def _block_edits(key_event):
            allowed_keys = {"Left", "Right", "Up", "Down", "Home", "End", "Shift_L", "Shift_R"}
            # allow arrow keys and copy
            if key_event.keysym in allowed_keys:
                return None
            if (key_event.state & 0x8 or key_event.state & 0x4) and key_event.keysym.lower() == "c":
                return None
            return "break"

        entry.bind("<Key>", _block_edits)
        entry.bind("<FocusOut>", lambda _e: self.close_cell_viewer())
        entry.bind("<Escape>", lambda _e: self.close_cell_viewer())
        entry.bind("<Return>", lambda _e: self.close_cell_viewer())

        self._cell_viewer = entry
        entry.after_idle(lambda: (entry.focus_force(), entry.icursor(0), entry.xview(0)))

    def close_cell_viewer(self):
        if self._cell_viewer is not None:
            self._cell_viewer.destroy()
            self._cell_viewer = None