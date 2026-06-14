from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.database.dependencies import get_db
from app.database.scan_models import Scan

router = APIRouter(
    prefix="/activity",
    tags=["Activity"]
)

@router.get("/")
def recent_activity(
    db: Session = Depends(get_db)
):

    scans = db.query(
        Scan
    ).order_by(
        Scan.created_at.desc()
    ).limit(10).all()

    return scans