from database import get_connection

def upload_content(upload_id, upload, user_id, likes):
    with get_connection() as connection:
        connection.execute(
            '''INSERT INTO uploads (upload_id, upload, user_id, likes) VALUES (?, ?, ?, ?)'''
            (upload_id, upload, user_id, likes)
        )

        