from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import ForeignKey

from sqlalchemy.orm import relationship

from app.database.base import Base


class Port(Base):

    __tablename__ = "ports"

    id = Column(
        Integer,
        primary_key=True
    )

    asset_id = Column(
        Integer,
        ForeignKey("assets.id")
    )

    port = Column(Integer)

    service = Column(String)

    asset = relationship(
        "Asset",
        back_populates="ports"
    )