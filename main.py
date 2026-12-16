from contextlib import asynccontextmanager

from fastapi import FastAPI

import database
from api import courses, enrollments, users


@asynccontextmanager
async def lifespan(app: FastAPI):
    await database.create_indexes()
    yield


app = FastAPI(title="Student Management System", lifespan=lifespan)

app.include_router(users.router)
app.include_router(courses.router)
app.include_router(enrollments.router)


@app.get("/")
async def root():
    return {"message": "Welcome to Student Management System"}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
