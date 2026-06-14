from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.database.dependencies import get_db
from app.database.scan_models import Scan

router = APIRouter(
    prefix="/history",
    tags=["History"]
)

@router.get("/")
def get_history(
    db: Session = Depends(get_db)
):

    scans = db.query(Scan).all()

    return scans