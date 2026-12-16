from fastapi import HTTPException
from pymongo.errors import DuplicateKeyError

from database import courses_collection
from models.course import CourseCreation, CourseResponse
from services.ids import to_object_id


def course_from_mongodb(doc) -> CourseResponse:
    return CourseResponse(
        id=str(doc['_id']),
        title=doc['title'],
        description=doc['description'],
        facilitator_name=doc['facilitator_name'],
    )


async def creating_course(course_info: CourseCreation) -> CourseResponse:
    if await courses_collection.find_one({'title': course_info.title}):
        raise HTTPException(status_code=400, detail="Course already exists")
    try:
        response = await courses_collection.insert_one(course_info.model_dump())
    except DuplicateKeyError:
        raise HTTPException(status_code=400, detail="Course already exists")
    creation = await courses_collection.find_one({'_id': response.inserted_id})
    return course_from_mongodb(creation)


async def get_course_by_id(course_id: str) -> CourseResponse:
    doc = await courses_collection.find_one({'_id': to_object_id(course_id, "course")})
    if not doc:
        raise HTTPException(status_code=404, detail="Course does not exist")
    return course_from_mongodb(doc)
