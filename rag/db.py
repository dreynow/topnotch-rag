# rag/memory_sqlite.py
import sqlite3
from typing import List, Tuple
import time

class SQLiteMemory:
    def __init__(self, db_path: str = "./chat_memory.db", max_history: int = 50):
        self.db_path = db_path
        self.max_history = max_history
        self.conn = sqlite3.connect(self.db_path, check_same_thread=False)
        self._create_table()

    def _create_table(self):
        with self.conn:
            self.conn.execute(
                """
                CREATE TABLE IF NOT EXISTS chat_history (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    timestamp REAL,
                    user_msg TEXT,
                    bot_msg TEXT
                )
                """
            )

    def add(self, user_msg: str, bot_msg: str):
        with self.conn:
            self.conn.execute(
                "INSERT INTO chat_history (timestamp, user_msg, bot_msg) VALUES (?, ?, ?)",
                (time.time(), user_msg, bot_msg)
            )
            # Ensure max_history limit
            self._trim_history()

    def _trim_history(self):
        with self.conn:
            count = self.conn.execute("SELECT COUNT(*) FROM chat_history").fetchone()[0]
            if count > self.max_history:
                # Delete oldest entries
                to_delete = count - self.max_history
                self.conn.execute(
                    "DELETE FROM chat_history WHERE id IN (SELECT id FROM chat_history ORDER BY timestamp ASC LIMIT ?)",
                    (to_delete,)
                )

    def get_context(self) -> str:
        with self.conn:
            rows = self.conn.execute(
                "SELECT user_msg, bot_msg FROM chat_history ORDER BY timestamp ASC"
            ).fetchall()
        context = ""
        for u, b in rows:
            context += f"You: {u}\nBot: {b}\n"
        return context.strip()

    def close(self):
        self.conn.close()
