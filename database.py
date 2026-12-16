import os

from motor.motor_asyncio import AsyncIOMotorClient

MONGO_URL = os.getenv("MONGO_URL", "mongodb://localhost:27017")
DATABASE_NAME = os.getenv("MONGO_DB", "student_management")

client = AsyncIOMotorClient(MONGO_URL)
db = client[DATABASE_NAME]

users_collection = db["users"]
courses_collection = db["courses"]
enrollments_collection = db["enrollments"]


async def create_indexes():
    """Uniqueness lives in the database, so two requests at once cannot create duplicates."""
    await users_collection.create_index("email", unique=True)
    await courses_collection.create_index("title", unique=True)
    await enrollments_collection.create_index([("student_id", 1), ("course_id", 1)], unique=True)
