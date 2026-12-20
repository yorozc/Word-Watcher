import sqlite3
from classes.word import Word

class DBManager:
    def __init__(self):
        self.__db_name = "wordRepo.db"

    def create_db(self):

        with sqlite3.connect(self.__db_name) as conn:
            c = conn.cursor()

            c.execute(
            """
            CREATE TABLE IF NOT EXISTS words(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                term TEXT NOT NULL,
                definition TEXT NOT NULL,
                context_sentence TEXT NOT NULL,
                source_type TEXT NOT NULL, 
                source_title TEXT NOT NULL,
                source_location TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
            """
            ) 
    
    def add_word(self, word_dict: dict) -> None:
        word = Word(word_dict["term"], word_dict["definition"], word_dict["context_sentence"], word_dict["source_type"], word_dict["source_title"], word_dict["source_location"])

        query = """
                INSERT INTO words (term, definition, context_sentence, source_type, source_title, source_location) VALUES (?, ?, ?, ?, ?, ?)
                """
        with sqlite3.connect(self.__db_name) as conn:
            c = conn.cursor()

            c.execute(query, (word.term, word.definition, word.context_sentence, word.source_type, word.source_title, word.source_location))
            word.id = c.lastrowid

    def del_word_id(self, id: int):
        query = f"""
                DELETE FROM words WHERE id=?;
                """

        with sqlite3.connect(self.__db_name) as conn:
            c = conn.cursor()
            c.execute(query, (id,))


    # TODO: make a search -> confirm -> delete pipeline and delete via id when user confirms in GUI (only word name now for tui testing)
    def del_word_name(self, word: Word):
        query = f"""
                DELETE FROM words WHERE term == ?;
                """

        with sqlite3.connect(self.__db_name) as conn:
            c = conn.cursor()
            c.execute(query, (word.term,))

    def edit_word(self, old_word: Word, updated_word: Word) -> None:
        query = """
            UPDATE words
            SET term = ?,
                definition = ?,
                context_sentence = ?,
                source_type = ?,
                source_title = ?,
                source_location = ?
            WHERE id = (
                SELECT id FROM words
                WHERE term = ?
                  AND definition = ?
                  AND context_sentence = ?
                LIMIT 1
            )
        """
        with sqlite3.connect(self.__db_name) as conn:
            c = conn.cursor()
            c.execute(
                query,
                (
                updated_word.term,
                updated_word.definition,
                updated_word.context_sentence,
                updated_word.source_type,
                updated_word.source_title,
                updated_word.source_location,
                old_word.term,
                old_word.definition,
                old_word.context_sentence,
                ),
            )


    def get_word_id(self, id: int):
        query = f"""
                SELECT * FROM words WHERE id = {id}
                """
        with sqlite3.connect(self.__db_name) as conn:
            c = conn.cursor()
            c.execute(query)

            word_data = c.fetchone()

        return word_data

    def get_word_name(self, term: str) -> list[Word]:
        query = """
                SELECT * FROM words WHERE term LIKE ?
                """
        with sqlite3.connect(self.__db_name) as conn:
            c = conn.cursor()
            c.execute(query, (f"{term}%",))

            word_data = c.fetchall()

        return self.validate_ouput(word_list=word_data)

    def get_all_words(self) -> list[Word]:
        query = """
                SELECT * FROM words;
                """
        with sqlite3.connect(self.__db_name) as conn:
            c = conn.cursor()
            c.execute(query)
            word_db = c.fetchall()

        # work with word object to have validation
        # when getting from db
        return self.validate_ouput(word_list=word_db)

    # sorting queries

    def sort_by_alphabet(self) -> list:
        query = f"""
                SELECT * from words ORDER BY term COLLATE NOCASE;
                """

        with sqlite3.connect(self.__db_name) as conn:
            c = conn.cursor()
            c.execute(query)
            word_data = c.fetchall()

        return self.validate_ouput(word_list=word_data)

    def sort_by_type(self) -> list:
        query = f"""
                SELECT * from words ORDER BY source_type, term COLLATE NOCASE;
                """

        with sqlite3.connect(self.__db_name) as conn:
            c = conn.cursor()
            c.execute(query)
            word_data = c.fetchall()

        return self.validate_ouput(word_list=word_data)

    def sort_by_title(self) -> list:
        query = f"""
                SELECT * from words ORDER BY source_title COLLATE NOCASE;
                """

        with sqlite3.connect(self.__db_name) as conn:
            c = conn.cursor()
            c.execute(query)
            word_data = c.fetchall()

        return self.validate_ouput(word_list=word_data)

    def sort_by_date(self) -> list:
        query = f"""
                SELECT * from words ORDER BY created_at;
                """

        with sqlite3.connect(self.__db_name) as conn:
            c = conn.cursor()
            c.execute(query)
            word_data = c.fetchall()

        return self.validate_ouput(word_data)

    def validate_ouput(self, word_list: list = None, word: Word = None) -> list[Word] | Word:
        if word_list != None:
            valid_word_data: list[Word] = []

            for entry in word_list:
                print(entry)
                
                res_word = Word(entry[1], entry[2], entry[3], entry[4], entry[5], entry[6])
                valid_word_data.append(res_word)

            print("="*20)
            return valid_word_data

        elif word != None:
            res_word = Word(word[1], word[2], word[3], word[4], word[5], word[6])
            print(res_word)
            print("="*20)
            return res_word




