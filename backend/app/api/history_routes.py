from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.database.dependencies import get_db
from app.database.scan_history_models import ScanHistory

router = APIRouter(
    prefix="/history",
    tags=["History"]
)


@router.get("/{asset_id}")
def get_history(
    asset_id: int,
    db: Session = Depends(get_db)
):

    history = db.query(
        ScanHistory
    ).filter(
        ScanHistory.asset_id == asset_id
    ).all()

    return history