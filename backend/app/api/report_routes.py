from fastapi import APIRouter
from fastapi.responses import FileResponse

from app.services.report_service import (
    generate_report
)

router = APIRouter(
    prefix="/report",
    tags=["Report"]
)

@router.post("/generate")
def create_report(data: dict):

    file_path = "security_report.pdf"

    generate_report(
        file_path,
        data
    )

    return FileResponse(
        file_path,
        media_type="application/pdf",
        filename="CyberShield_Report.pdf"
    )