from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app= FastAPI()

students = [
    {"id": 1, "name": "Nguyen Van A"},
    {"id": 2, "name": "Tran Thi B"},
    {"id": 3, "name": "Le Van C"}
]
courses = [
    {"id": 1, "name": "FastAPI Basic", "capacity": 2},
    {"id": 2, "name": "Python OOP", "capacity": 2}
]
registrations = [
    {"id": 1, "student_id": 1, "course_id": 1},
    {"id": 2, "student_id": 2, "course_id": 1}
]

class RegistrationCreate(BaseModel):
    student_id: int
    course_id: int

@app.get("/registrations")
def get_registrations():
    return registrations

@app.post("/registrations")
def create_registrations(registrations:RegistrationCreate):
    student=next((s for s in students if s["id"]==registrations.student_id), None)
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    course=next((c for c in courses if c["id"]==registrations.course_id), None)
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    
    for item in registrations:
        if item["student_id"]==registrations.student_id and item["course_id"]==registrations.course_id:
            raise HTTPException(status_code=400, detail="Student already registered for this course")
        
    total=0
    for item in registrations:
        if item["course_id"]==registrations.course_id:
            total+=1
    if total >= course["capacity"]:
        raise HTTPException(status_code=400, detail="Course is full")
    
    new_registrations={
        "id": len(registrations)+1,
        "student_id": registrations.student_id,
        "course_id": registrations.course_id
    }
    registrations.append(new_registrations)
    return new_registrations





