# ! Student management API
"""
In this project, we build a student management API using FastAPI.

- Problem Statement :
- create a Student Management API that allows users to manage student records.

- The API should supports
    1. Display all student
    2. Search a student by ID
    3. Add a new student
    4. Update student details
    5. Delete a student
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# ! create database
students = {
    "s101" : {"name" : "Rahul", "age" : 22, "course" : "MCA", "marks" : 91},
    "s102" : {"name" : "Abhi", "age" : 23, "course" : "IIT", "marks" : 99},
    "s103" : {"name" : "Neha", "age" : 24, "course" : "BCA", "marks" : 82},
    "s104" : {"name" : "Sus", "age" : 25, "course" : "BSC", "marks" : 87},
    "s105" : {"name" : "Sidhu", "age" : 21, "course" : "MSC", "marks" : 98}
}

# Create pydantic model
class student(BaseModel):
    student_id : str
    name : str
    age : int
    course : str
    marks : int

class student_update(BaseModel):
    name : str
    age : int
    course : str
    marks : int

# ! Display all students
@app.get("/students")
def get_students():

    return {
        "status" : "success",
        "total_students" : len(students),
        "students" : students
    }

# ! Get Search by Id
@app.get("/students{student_id}")
def get_student(student_id : str):

    if student_id not in students:
        raise HTTPException(
            status_code = 404,
            detail = f"student with id {student_id} does not exits"
        )

    return {
        "status" : "success",
        "student" : students[student_id]
    }