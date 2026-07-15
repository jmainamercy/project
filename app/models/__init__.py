from models import user, upload

def create_tables():
    user.create_table()
    upload.create_table()