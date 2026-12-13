import tkinter as tk
from classes.word import Word


class EditWindow(tk.Toplevel):
    def __init__(self, parent, word: Word, on_save):
        super().__init__(parent)
        self.word = word
        self.on_save = on_save

        self.title(f"Edit Word — {word.term}")
        self.resizable(False, False)

        # Make this window act as a modal dialog attached to the main window
        self.transient(parent)
        self.grab_set()

        container = tk.Frame(self, padx=20, pady=20)
        container.grid(row=0, column=0, sticky="nsew")

        # Term
        tk.Label(container, text="Term:").grid(row=0, column=0, sticky="w", pady=4)
        self.term_entry = tk.Entry(container, width=28)
        self.term_entry.insert(0, word.term)
        self.term_entry.grid(row=0, column=1, sticky="w", pady=4)

        # Definition
        tk.Label(container, text="Definition:").grid(row=1, column=0, sticky="w", pady=4)
        self.definition_entry = tk.Entry(container, width=28)
        self.definition_entry.insert(0, word.definition)
        self.definition_entry.grid(row=1, column=1, sticky="w", pady=4)

        # Original Sentence
        tk.Label(container, text="Original Sentence:").grid(row=2, column=0, sticky="w", pady=4)
        self.context_sentence_entry = tk.Entry(container, width=28)
        self.context_sentence_entry.insert(0, word.context_sentence)
        self.context_sentence_entry.grid(row=2, column=1, sticky="w", pady=4)

        # Source Title
        tk.Label(container, text="Source Title:").grid(row=3, column=0, sticky="w", pady=4)
        self.source_title_entry = tk.Entry(container, width=28)
        self.source_title_entry.insert(0, word.source_title)
        self.source_title_entry.grid(row=3, column=1, sticky="w", pady=4)

        # Source Type
        tk.Label(container, text="Source Type:").grid(row=4, column=0, sticky="w", pady=(8, 2))
        self.st_var = tk.StringVar(value=str(word.source_type).lower())

        radio_frame = tk.Frame(container)
        radio_frame.grid(row=5, column=0, columnspan=2, sticky="w", pady=(0, 6))

        tk.Radiobutton(radio_frame, text="Article", variable=self.st_var, value="article").grid(row=0, column=0, sticky="w", padx=(0, 12))
        tk.Radiobutton(radio_frame, text="Book", variable=self.st_var, value="book").grid(row=0, column=1, sticky="w")
        tk.Radiobutton(radio_frame, text="Paper", variable=self.st_var, value="paper").grid(row=1, column=0, sticky="w", padx=(0, 12))
        tk.Radiobutton(radio_frame, text="Website", variable=self.st_var, value="website").grid(row=1, column=1, sticky="w")
        tk.Radiobutton(radio_frame, text="Other", variable=self.st_var, value="other").grid(row=2, column=0, sticky="w")

        # Source Location
        tk.Label(container, text="Source Location:").grid(row=6, column=0, sticky="w", pady=4)
        self.source_location_entry = tk.Entry(container, width=28)
        if word.source_location:
            self.source_location_entry.insert(0, word.source_location)
        self.source_location_entry.grid(row=6, column=1, sticky="w", pady=4)

        # Action Buttons
        btn_frame = tk.Frame(container)
        btn_frame.grid(row=7, column=0, columnspan=2, pady=(14, 0))

        tk.Button(btn_frame, text="Save", width=10, command=self.save_changes).grid(row=0, column=0, padx=6)
        tk.Button(btn_frame, text="Cancel", width=10, command=self.destroy).grid(row=0, column=1, padx=6)

        self.bind("<Escape>", lambda _e: self.destroy())
        self.term_entry.focus_set()

    def save_changes(self):
        term = self.term_entry.get().strip()
        definition = self.definition_entry.get().strip()
        context_sentence = self.context_sentence_entry.get().strip()
        source_type = self.st_var.get()
        source_title = self.source_title_entry.get().strip()
        location_raw = self.source_location_entry.get().strip()
        source_location = location_raw if location_raw else None

        if not term or not definition:
            return

        updated_word = Word(
            term=term,
            definition=definition,
            context_sentence=context_sentence,
            source_type=source_type,
            source_title=source_title,
            source_location=source_location,
        )
        self.on_save(self.word, updated_word)
        self.destroy()
