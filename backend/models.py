from pydantic import BaseModel, Field
from typing import Optional

class StudentIn(BaseModel):
    full_name: str
    marks: int = Field(..., ge=1, le=100)
    fee_paid: bool

class StudentOut(StudentIn):
    id: str
    status: str
