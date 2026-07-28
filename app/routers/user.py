from fastapi import APIRouter
from schemas.user import User
from repositories.user import register_user, view_details

router = APIRouter(prefix = "/user", tags = ["users"])

@router.post("/")
def api_register_user(user: User):
    register_user(
        user.user_id,
        user.user_name,
        user.hashed_pwd,
        user.phone_number,
        user.email,
        user.bio
    )
    return{"message": "Registered successfully", "user":user}

@router.get("/")
def api_view_user_details(user:User):
    return view_details()

