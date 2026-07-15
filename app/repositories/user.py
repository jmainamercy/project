from database import get_connection

def register_usesr(user_id, user_name, hashed_pwd, email, phone_number,bio):
    with get_connection() as connection:
        connection.execute(
            '''INSERT INTO users(user_id, user_name, hashed_pwd, email, phone_number,bio) VALUES(?, ?, ?, ?, ?, ?)''',
            (user_id, user_name, hashed_pwd, email, phone_number,bio)
        )


def view_details(user_id):
    with get_connection() as connection:
        connection.execute(
            '''SELECT * FROM users WHERE user_id = ?''',(user_id,)
        )

