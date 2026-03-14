from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from bson import ObjectId
from database import students_col
from models import StudentIn, StudentOut

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)

PASSING_MARKS = 60

def compute_status(marks: int, fee_paid: bool) -> str:
    if marks >= PASSING_MARKS:
        return "Pass" if fee_paid else "Pay fees to check result"
    return "Fail"

def serialize(doc) -> dict:
    return {
        "id": str(doc["_id"]),
        "full_name": doc["full_name"],
        "marks": doc["marks"],
        "fee_paid": doc["fee_paid"],
        "status": compute_status(doc["marks"], doc["fee_paid"]),
    }

@app.get("/students", response_model=list[StudentOut])
async def get_students():
    return [serialize(s) async for s in students_col.find()]

@app.post("/students", response_model=StudentOut, status_code=201)
async def create_student(student: StudentIn):
    result = await students_col.insert_one(student.model_dump())
    doc = await students_col.find_one({"_id": result.inserted_id})
    return serialize(doc)

@app.put("/students/{student_id}", response_model=StudentOut)
async def update_student(student_id: str, student: StudentIn):
    oid = ObjectId(student_id)
    result = await students_col.update_one({"_id": oid}, {"$set": student.model_dump()})
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Student not found")
    doc = await students_col.find_one({"_id": oid})
    return serialize(doc)

@app.delete("/students")
async def delete_students(ids: list[str]):
    oids = [ObjectId(i) for i in ids]
    await students_col.delete_many({"_id": {"$in": oids}})
    return {"deleted": len(oids)}
