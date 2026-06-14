from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session
from sqlalchemy import func

from app.database.dependencies import get_db

from app.database.asset_models import Asset
from app.database.port_models import Port
from app.database.scan_models import Scan

router = APIRouter(
    prefix="/dashboard",
    tags=["Dashboard"]
)

@router.get("/stats")
def get_stats(
    db: Session = Depends(get_db)
):

    total_assets = db.query(
        Asset
    ).count()

    total_ports = db.query(
        Port
    ).count()

    total_scans = db.query(
        Scan
    ).count()

    online_assets = db.query(
        Asset
    ).filter(
        Asset.status == "up"
    ).count()

    avg_risk = db.query(
        func.avg(Scan.risk_score)
    ).scalar()

    if avg_risk is None:
        avg_risk = 0

    return {
        "total_assets": total_assets,
        "total_ports": total_ports,
        "total_scans": total_scans,
        "online_assets": online_assets,
        "average_risk": round(avg_risk, 2)
    }