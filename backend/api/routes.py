from fastapi import APIRouter
from pydantic import BaseModel

from backend.services.moderation_service import analyze_text

router = APIRouter()

class ContentRequest(BaseModel):
    text: str

@router.post("/analyze")
def analyze(req: ContentRequest):

    result = analyze_text(req.text)

    return result