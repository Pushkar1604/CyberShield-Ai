from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.database.dependencies import get_db

from app.database.asset_models import Asset
from app.database.port_models import Port

from app.database.scan_models import Scan
from app.database.scan_history_models import ScanHistory

from app.scanner.port_scanner import scan_target
from app.scanner.scanner_schema import ScanRequest
from app.scanner.risk_engine import calculate_risk
from app.scanner.cve_engine import get_cves

router = APIRouter(
    prefix="/scanner",
    tags=["Scanner"]
)


@router.post("/scan")
def scan(
    request: ScanRequest,
    db: Session = Depends(get_db)
):

    result = scan_target(
        request.target
    )

    if "error" in result:
        return result

    asset = db.query(Asset).filter(
        Asset.host == result["host"]
    ).first()

    if not asset:

        asset = Asset(
            host=result["host"],
            status=result["status"]
        )

        db.add(asset)
        db.commit()
        db.refresh(asset)

    for port_data in result["ports"]:

        existing_port = db.query(Port).filter(
            Port.asset_id == asset.id,
            Port.port == port_data["port"]
        ).first()

        if not existing_port:

            port = Port(
                asset_id=asset.id,
                port=port_data["port"],
                service=port_data["service"]
            )

            db.add(port)

    db.commit()

    all_cves = []

    for port in result["ports"]:

        cves = get_cves(
            port["service"]
        )

        if cves:

            port["cves"] = cves

            all_cves.extend(cves)

    risk = calculate_risk(
        result["ports"]
    )

    result.update(risk)

    history = ScanHistory(
        asset_id=asset.id,
        risk_score=risk["risk_score"],
        severity=risk["severity"]
    )

    db.add(history)

    scan_record = Scan(
        asset_id=asset.id,
        risk_score=risk["risk_score"]
    )

    db.add(scan_record)

    db.commit()

    return {
        **result,
        **risk,
        "vulnerabilities": all_cves
    }