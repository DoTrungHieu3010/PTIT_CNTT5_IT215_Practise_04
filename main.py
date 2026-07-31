
from pydantic import BaseModel, EmailStr, Field
from fastapi import FastAPI, HTTPException
from student_service import *

app = FastAPI()


@app.get("/")
def home():
    return {
        "message": "Student API"
    }


@app.get("/students")
def get_students():
    return {
        "message": "Success",
        "data": get_all_students()
    }

@app.get("/students/search")
def search_student(name: str):
    result = search_students(name)

    if len(result) == 0:
        raise HTTPException(status_code=404, detail="Student not found")

    return {
        "message": "Success",
        "data": result
    }


@app.get("/students/filter")
def filter_student(max_age: int):
    result = filter_students(max_age)

    if len(result) == 0:
        raise HTTPException(status_code=404, detail="Student not found")

    return {
        "message": "Success",
        "data": result
    }
    

class Student(BaseModel):
    id: str = Field(..., min_length=1)
    full_name: str = Field(..., min_length=1)
    email: EmailStr
    age: int = Field(..., ge=18, le=60)
    is_active: bool

@app.post("/students", status_code=201)
def create_student(student: Student):
    result = add_student(student)

    if result["statusCode"] == 400:
        raise HTTPException(status_code=400, detail= result)

    return result

    
@app.get("/students/{student_id}")
def get_student(student_id: str):
    student = get_student_by_id(student_id)

    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")

    return {
        "message": "Success",
        "data": student
    }
    
    
    