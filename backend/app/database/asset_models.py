from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import DateTime

from sqlalchemy.orm import relationship

from sqlalchemy.sql import func

from app.database.base import Base


class Asset(Base):

    __tablename__ = "assets"

    id = Column(
        Integer,
        primary_key=True
    )

    host = Column(
        String,
        unique=True
    )

    status = Column(String)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    ports = relationship(
        "Port",
        back_populates="asset",
        cascade="all, delete"
    )