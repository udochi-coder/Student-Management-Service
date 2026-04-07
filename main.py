from fastapi import FastAPI, HTTPException
from api import users,courses,enrollments



app=FastAPI(title="Student Management System")


app.include_router(users.router)
app.include_router(courses.router)
app.include_router(enrollments.router)



@app.get("/")
async def root():
    return {"message": "Welcome to Student Management System"}

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)



