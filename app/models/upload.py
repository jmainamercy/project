from database import get_connection

def create_table():
    with get_connection as connection:
        connection.execute(
            '''CREATE TABLE IF NOT EXISTS uploads(
            uploads_id TEXT PRIMARY KEY,
            user_id TEXT FOREIGN KEY(user_id)
            REFERENCES users(user_id),
            upload TEXT NOT NULL,
            likes TEXT NOT NULL
            )'''
        )