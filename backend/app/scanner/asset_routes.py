from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.database.dependencies import get_db
from app.database.asset_models import Asset

router = APIRouter(
    prefix="/assets",
    tags=["Assets"]
)

@router.get("/")
def get_assets(
    db: Session = Depends(get_db)
):

    assets = db.query(Asset).all()

    return assets