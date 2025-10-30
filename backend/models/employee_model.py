# backend/models/employee_model.py

from pydantic import BaseModel
from typing import List, Optional

class Employee(BaseModel):
    name: str
    skills: List[str]
    experience_years: int
    projects: List[str]
    availability: str
    description: Optional[str] = None  # Optional field for RAG generated summary
