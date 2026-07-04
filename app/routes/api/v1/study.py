from fastapi import APIRouter

from app.schemas.study_schema import StudyRequest
from app.services.study_service import process_study_topic

router = APIRouter()

@router.post("/study")
def study(req: StudyRequest):
    return process_study_topic(
        req.topic,
        req.difficulty,
        req.hours_available
    )