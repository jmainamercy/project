from pydantic import BaseModel

class User(BaseModel):
    user_id: str
    user_name: str
    hashed_pwd: str
    phone_number: str
    email: str
    bio: str