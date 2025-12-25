from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

class StudentIn(BaseModel):
    first_name: str
    last_name: str
    average: float

class StudentOut(BaseModel):
    id: int
    first_name: str
    last_name: str
    average: float
    passed: bool

students_db = []
PASSING_GRADE = 1.5

def find_student_by_id(student_id):
    for s in students_db:
        if s["id"] == student_id:
            return s
    return None

app = FastAPI()

@app.get("/students", response_model=List[StudentOut])
def get_students():
    return students_db


@app.post("/students", response_model=StudentOut)
def create_student(student: StudentIn):
    new_student = {
        "id": students_db[-1]["id"] + 1 if len(students_db) > 0 else 1,
        "first_name": student.first_name,
        "last_name": student.last_name,
        "average": student.average,
        "passed": student.average >= PASSING_GRADE
    }
    students_db.append(new_student)
    return new_student

@app.get("/students/{student_id}", response_model=StudentOut)
def get_student(student_id: int):
    student = find_student_by_id(student_id)
    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")
    return student

@app.put("/students/{student_id}", response_model=StudentOut)
def update_student(student_id: int, student_in: StudentIn):
    student = find_student_by_id(student_id)
    if student is not None:
        student["first_name"] = student_in.first_name
        student["last_name"] = student_in.last_name
        student["average"] = student_in.average
        student["passed"] = student_in.average >= PASSING_GRADE
        return student
    raise HTTPException(status_code=404, detail="Student not found.")

@app.delete("/students/{student_id}", response_model=StudentOut)
def delete_student(student_id: int):
    for i, s in enumerate(students_db):
        if s["id"] == student_id:
            return students_db.pop(i)
    raise HTTPException(status_code=404, detail="Student not found.")