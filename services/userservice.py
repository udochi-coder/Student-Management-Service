from bson.errors import InvalidId

from database import users_collection
from models.user import UserCreation, UserLogin
from fastapi import HTTPException
from bson import ObjectId



def user_from_mongodb(doc) -> UserLogin:
    return UserLogin(
        id=str(doc["_id"]),
        name=doc["name"],
        email=doc["email"],
        role=doc["role"]
    )


async def creating_user(user_info: UserCreation) -> UserLogin:
    existing_user = await users_collection.find_one({"email": user_info.email})
    if existing_user:
        raise HTTPException(status_code=400, detail="email already exists")

    user_dictionary = user_info.model_dump()
    response = await users_collection.insert_one(user_dictionary)
    creation = await users_collection.find_one({"_id": response.inserted_id})
    return user_from_mongodb(creation)




async def get_user_by_id(user_id: str) -> UserLogin:
    try:
        object_id=ObjectId(user_id)
    except InvalidId:
        raise HTTPException(status_code=400, detail="Invalid user id")
    doc = await users_collection.find_one({"_id": object_id})
    if not doc:
        raise HTTPException(status_code=404, detail="User does not exist")

    return user_from_mongodb(doc)
