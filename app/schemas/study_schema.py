from pydantic import BaseModel
from typing import Literal

class StudyRequest(BaseModel):
    topic: str
    difficulty: Literal["easy", "intermediate", "hard"] = "intermediate"
    hours_available: int = 5