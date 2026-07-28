from fastapi import APIRouter
from schemas.upload import Upload
from repositories.upload import upload_content

router = APIRouter(prefix="/uploads", tags=["uploads"])

@router.post("/")
def api_post_content(upload: Upload):
    upload_content(
        upload.upload_id,
        upload.upload,
        upload.user_id,
        upload.likes
    )
    return{"message": "Posted!", "upload":upload}
