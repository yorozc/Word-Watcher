# Word-Watcher
---
A vocabulary repository of words built to help you capture, organize, and review words encountered while reading or learning a language.

## Features
---
* **Rich Vocabulary Entries:** Save each word alongside its definition, original context sentence, source type (*Article*, *Book*, *Paper*, *Website*, or *Other*), source title, and source location.
* **Search & Sort:** Quickly filter entries using partial keyword matching in the search bar or organize your list by date added, alphabetical order, or source type.
* **Inline Cell Inspection:** Click any cell in the table and use the Left/Right arrow keys to scrub smoothly through long definitions or sentences without losing table compactness.
* **Context-Menu Editing & Deletion:** Right-click (or `Ctrl+Click` on macOS) any row to open a pop-out edit dialog pre-filled with that entry's details or delete records directly from the table.
* **Local SQLite Storage:** All entries are persisted locally in a SQLite database (`wordRepo.db`) with zero external setup required.

## Installation
---
1. Make sure you have **Python 3.14** or higher installed (with `tkinter` enabled).
2. Clone the repository and navigate into the project directory:
```bash
git clone https://github.com/yorozc/Word-Watcher.git
cd Word-Watcher
```

## Usage
---
Launch the app from the root directory
```bash
python3 main.py
```

## Quick Guide
---
- **Add a Word**: In order to add a word to the repository, fill out the form on the right-hand panel and click Add to save the entry to both the database and display panel
- **View Full Cell Text**: If any of the cells have text that is cutoff, click the cell and you can scroll through using left or right arrow keys (← or →)
- **Edit or Delete**: Right-click any row in the table and select Edit to show a menu that'll allow you to edit the word's fields in a modal window, or Delete to remove it.
- **Search & Filter**: Type a partial or full term into the top search bar and click **Search**, or use the dropdown menu to sort the entries

## Project Structure
---
```plaintext
word-watcher/
├── main.py                  # Application entry point
├── application.py           # Main controller coordinating UI callbacks and database operations
├── classes/
│   ├── word.py              # Word data model
│   └── word_abc.py          # Abstract base definitions and source types
├── database/
│   └── db_manager.py        # SQLite connection, schema setup, and parameterized CRUD queries
└── gui/
    ├── display.py           # ttk.Treeview table, inline cell viewer, and right-click context menu
    ├── edit_window.py       # Modal Toplevel form for editing existing entries
    └── form.py              # Side-panel input form for adding new words
```

