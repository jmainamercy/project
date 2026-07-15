from pydantic import BaseModel

class Upload:
    upload_id: str
    upload: str
    user_id: str
    likes: str

    