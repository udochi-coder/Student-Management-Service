from database import enrollments_collection,users_collection,courses_collection
from models.enrollment import EnrollmentCreation,GradesAssignment,EnrollmentResponse
from bson import ObjectId
from fastapi import HTTPException


async def enroll_student(doc: EnrollmentCreation):
    student = await users_collection.find_one({
        "_id": ObjectId(doc.student_id),
        "role": "student"
    })
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    course = await courses_collection.find_one({"_id": ObjectId(doc.course_id)})
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    Alreadyexisting= await enrollments_collection.find_one({
        "student_id": doc.student_id,
        "course_id": doc.course_id
    })
    if  Alreadyexisting:
        raise HTTPException(status_code=400, detail="Student has already been enrolled")

    enrollment={"student_id":doc.student_id,"course_id":doc.course_id, "grade": None}
    response=await enrollments_collection.insert_one(enrollment)
    creation=await enrollments_collection.find_one({"_id": response.inserted_id})
    return EnrollmentResponse(
        id=str(creation["_id"]),
        student_id=creation["student_id"],
        course_id=creation["course_id"],
        grade=creation["grade"]
    )


async def assign_grades(doc: GradesAssignment):
    enrollment = await enrollments_collection.find_one({
        "student_id": doc.student_id,
        "course_id": doc.course_id
    })
    if not enrollment:
        raise HTTPException(status_code=404, detail="Student is not enrolled for this course")
    await enrollments_collection.update_one(
        {"_id": enrollment["_id"]},
    {"$set": {"grade": doc.grade}},

    )
    updated_enrollment = await enrollments_collection.find_one({"_id": enrollment["_id"]})
    return EnrollmentResponse(
        id=str(updated_enrollment["_id"]),
        student_id=updated_enrollment["student_id"],
        course_id=updated_enrollment["course_id"],
        grade=updated_enrollment["grade"]
    )