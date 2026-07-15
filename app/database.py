import sqlite3
from contextlib import contextmanager

sqlite_file_name = 'tiktok.db'

@contextmanager
def get_connection():
    connection = sqlite3.connect(sqlite_file_name)
    connection.row_factory = sqlite3.Row
    try:
        yield connection
        connection.commit()
    finally:
        connection.close()

