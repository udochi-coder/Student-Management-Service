from fastapi import HTTPException
from pymongo.errors import DuplicateKeyError

from database import courses_collection, enrollments_collection, users_collection
from models.enrollment import EnrollmentCreation, EnrollmentResponse, GradesAssignment
from services.ids import to_object_id


def enrollment_from_mongodb(doc) -> EnrollmentResponse:
    return EnrollmentResponse(
        id=str(doc["_id"]),
        student_id=doc["student_id"],
        course_id=doc["course_id"],
        grade=doc["grade"],
    )


async def enroll_student(doc: EnrollmentCreation) -> EnrollmentResponse:
    student = await users_collection.find_one({
        "_id": to_object_id(doc.student_id, "student"),
        "role": "student"
    })
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    course = await courses_collection.find_one({"_id": to_object_id(doc.course_id, "course")})
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")

    enrollment = {"student_id": doc.student_id, "course_id": doc.course_id, "grade": None}
    try:
        response = await enrollments_collection.insert_one(enrollment)
    except DuplicateKeyError:
        raise HTTPException(status_code=400, detail="Student has already been enrolled")
    return enrollment_from_mongodb(await enrollments_collection.find_one({"_id": response.inserted_id}))


async def assign_grades(doc: GradesAssignment) -> EnrollmentResponse:
    updated = await enrollments_collection.find_one_and_update(
        {"student_id": doc.student_id, "course_id": doc.course_id},
        {"$set": {"grade": doc.grade}},
        return_document=True,
    )
    if not updated:
        raise HTTPException(status_code=404, detail="Student is not enrolled for this course")
    return enrollment_from_mongodb(updated)
