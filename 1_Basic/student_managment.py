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

# !Post : Add new student
@app.post("/students")
def add_students(data : student):

    # ! Error 1 : Duplicate Student Id
    if data.student_id in students:
        raise HTTPException(
            status_code = 400,
            detail = "Student Id already exits"
        )

    #! Error 2: Empty student name
    if data.name.strip() == "":
        raise HTTPException (
            status_code = 400,
            detail = "Student name cannot empty"
        )

    #! Error 3: Age less then 18
    if data.age < 18:
        raise HTTPException(
            status_code = 400,
            detail = "Student Age must be at least 18"
        )

    # ! Error 4: Mark greater then 100
    if data.marks > 100:
        raise HTTPException(
            status_code = 400,
            detail = "Marks cannot be greater then 100"
        )


    # ! Add Student to DataBase
    students[data.student_id] = {
        "name" : data.name.strip(),
        "age" : data.age,
        "course" : data.course,
        "marks" : data.marks
    }

    return {
        "status" : "success",
        "message" : "student added successfully",
        "students" : students[data.student_id]
    }

# ! PUT : UPDATE STUDENT DETAILS
@app.put("/students/{student_id}")
def update_student(student_id : str, data: student_update):

    #! Error 1: Student not found
    if student_id not in students:
        raise HTTPException(
            status_code = 404,
            detail = "Student not found"
        )

    #! Empty Student name
    if data.name.strip() == "":
        raise HTTPException (
            status_code = 400,
            detail = "Student name cannot Empty"
        )

    #! Error 3: Age less Then 18
    if data.age < 18:
        raise HTTPException(
            status_code = 400,
            detail = "Student age must be greater then 18"
        )

    #! Error 4 : Invalid mark
    if data.marks < 0 and data.marks > 100:
        raise HTTPException(
            status_code = 400,
            detail = "Mark must be greater then 0 and 100"
        )

    #! Update Student details
    students[student_id] = {
        "name" : data.name.strip(),
        "age" : data.age,
        "course" : data.course,
        "marks" : data.marks,
    }

    return {
        "status" : "success",
        "message" : "Student update successfully",
        "student" : students[student_id]
    }

#! DELETE : Remove Students

@app.delete("students/{student_id}")
def delete_student(student_id : str):

    #! Error 1 : Student not found 
    if student_id not in students:
        raise HTTPException(
            status_code = 404,
            detail = "Student not found"
        )

    #! DELETE STUDENT 
    deleted_student = students.pop(student_id)

    return {
        "status" : "success",
        "message" : "Student deleted successfully",
        "deleted_student" : deleted_student
    }