from fastapi import HTTPException
from pymongo.errors import DuplicateKeyError

from database import users_collection
from models.user import UserCreation, UserLogin
from services.ids import to_object_id


def user_from_mongodb(doc) -> UserLogin:
    return UserLogin(
        id=str(doc["_id"]),
        name=doc["name"],
        email=doc["email"],
        role=doc["role"]
    )


async def creating_user(user_info: UserCreation) -> UserLogin:
    # The unique index on email is the real guard; this check gives a clear message first.
    if await users_collection.find_one({"email": user_info.email}):
        raise HTTPException(status_code=400, detail="email already exists")
    try:
        response = await users_collection.insert_one(user_info.model_dump())
    except DuplicateKeyError:
        raise HTTPException(status_code=400, detail="email already exists")
    creation = await users_collection.find_one({"_id": response.inserted_id})
    return user_from_mongodb(creation)


async def get_user_by_id(user_id: str) -> UserLogin:
    doc = await users_collection.find_one({"_id": to_object_id(user_id, "user")})
    if not doc:
        raise HTTPException(status_code=404, detail="User does not exist")
    return user_from_mongodb(doc)
