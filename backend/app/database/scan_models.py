from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import DateTime
from sqlalchemy import ForeignKey

from sqlalchemy.sql import func

from app.database.base import Base

class Scan(Base):

    __tablename__ = "scans"

    id = Column(
        Integer,
        primary_key=True
    )

    asset_id = Column(
        Integer,
        ForeignKey("assets.id")
    )

    risk_score = Column(Integer)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )