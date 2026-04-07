from bson.errors import InvalidId

from database import courses_collection
from models.course import CourseCreation,CourseResponse
from fastapi import HTTPException
from bson import ObjectId


def  course_from_mongodb(doc) -> CourseResponse:
    return CourseResponse(
        id=str(doc['_id']),
        title=doc['title'],
        description=doc['description'],
        facilitator_name=doc['facilitator_name'],
    )


async def creating_course(course_info:CourseCreation) -> CourseResponse :
    existing_course = await courses_collection.find_one({ 'title': course_info.title})
    if existing_course:
        raise HTTPException(status_code=400, detail="Course already exists")

    course_dictionary= course_info.model_dump()
    response = await courses_collection.insert_one(course_dictionary)
    creation=await courses_collection.find_one({'_id': response.inserted_id})
    return course_from_mongodb(creation)

async def get_course_by_id(course_id: str) -> CourseResponse :
    try:
        object_id= ObjectId(course_id)
    except InvalidId:
        raise HTTPException(status_code=400, detail="Invalid course id")

    doc = await courses_collection.find_one({'_id': object_id})
    if not doc:
        raise HTTPException(status_code=400, detail="Course does not exist")
    return course_from_mongodb(doc)