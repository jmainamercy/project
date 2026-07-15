from database import get_connection

def create_table():
    with get_connection as connection:
        connection.execute(
        '''CREATE TABLE IF NOT EXISTS users(
        user_id TEXT PRIMARY KEY NOT NULL,
        user_name TEXT NOT NULL,
        hashed_pwd TEXT NOT NULL,
        email TEXT NOT NULL,
        phone_number TEXT NOT NULL,
        bio TEXT NOT NULL
        )'''
        )

    