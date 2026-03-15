from fastapi import FastAPI;
from pydantic import BaseModel;
# Create FastAPI application
app = FastAPI();

students = [
    {"id": 1, "name": "Rahul", "course": "Computer Science"},
    {"id": 2, "name": "Anita", "course": "Electronics"},
    {"id": 3, "name": "Vikram", "course": "Mechanical"}
]

class Student (BaseModel):
    id:int
    name:str
    course:str

# First API endpoint

@app.get("/")
def home():
    return {"message": "Welcome to FastAPI Student API"};

# Get all students
@app.get("/students")
def get_students():
    return students

# Create new student

@app.post("/student")
def create_students(student: Student):
    students.append(student)
    return {
        "message": "Student created successfully",
        "student": student
    }

# Get student by ID

@app.get("/students/{student_id}")
def get_student(student_id: int):

    for student in students:
        if student["id"] == student_id:
            return student

    return {"error": "Student not found"}


# Update student
@app.put("/students/{student_id}")
def update_student(student_id: int, updated_student:Student):
    for index, student in enumerate(students):

        if student["id"] == student_id:
            students[index] = updated_student.model_dump()
            return{
                "message": "Student updated successfully",
                "student": updated_student
            }
        return{
            "error": "student not found"
        }

          


# Delete student
@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    for index, student in enumerate(students):
        if student["id"] == student_id:
            deleted_student = students.pop(index)
            return {
                "message": "student deleted successfully",
                "student": deleted_student

                 }
        
        
    return {

        "error": "student not found"
    }


# Filter students by course
@app.get("/students/course_search/")
def filter_students(course: str):
    # case insensitive search
    filtered_students = [
        student for student in students
        if course.lower() in student["course"].lower()        
    ]
    if filtered_students:
        return {
            "student": filtered_students
        }
    return {
        "message": f"no student found for '{course}'"
    }
    
