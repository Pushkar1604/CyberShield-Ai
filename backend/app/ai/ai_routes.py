from fastapi import APIRouter

from app.ai.gemini_client import analyze_security

router = APIRouter(
    prefix="/ai",
    tags=["AI"]
)

@router.post("/analyze")
def analyze(data: dict):

    result = analyze_security(
        data
    )

    return {
        "analysis": result
    }