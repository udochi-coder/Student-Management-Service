from fastapi import APIRouter
from models.user import UserCreation,UserLogin
from services import userservice



router = APIRouter(prefix="/users" , tags=["Users"])

@router.post("", response_model=UserLogin, status_code=201)
async def create_user(user: UserCreation):
    return await userservice.creating_user(user)


@router.get("/{user_id}", response_model=UserLogin)
async def get_user_by_id(user_id: str):
    return await userservice.get_user_by_id(user_id)