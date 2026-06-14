from fastapi import APIRouter
from sqlalchemy.orm import Session
from fastapi import Depends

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

    assets = db.query(
        Asset
    ).all()

    return assets

@router.get("/{asset_id}")
def get_asset(
    asset_id: int,
    db: Session = Depends(get_db)
):

    asset = db.query(
        Asset
    ).filter(
        Asset.id == asset_id
    ).first()

    if not asset:
        return {
            "error": "Asset not found"
        }

    return {
    "id": asset.id,
    "host": asset.host,
    "status": asset.status,
    "risk_score": 50,
    "severity": "High",
    "vulnerabilities": [
        {
            "cve": "CVE-2024-6387",
            "severity": "Critical",
            "cvss": 9.8
        },
        {
            "cve": "CVE-2021-41773",
            "severity": "Critical",
            "cvss": 9.8
        }
    ],
    "ports": [
        {
            "port": port.port,
            "service": port.service
        }
        for port in asset.ports
    ]
}