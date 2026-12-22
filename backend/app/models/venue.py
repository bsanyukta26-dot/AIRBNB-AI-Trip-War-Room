from sqlalchemy import (
    Column,
    Integer,
    String,
    Numeric,
    Float,
    Text,
    JSON,
    Boolean
)

from backend.app.db import Base


class Venue(Base):
    __tablename__ = "venues"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(150), nullable=False, index=True)
    destination = Column(String(150), nullable=False, index=True)
    category = Column(String(50), nullable=False)
    price_per_person = Column(Numeric(10, 2), nullable=False)
    dietary_tags = Column(JSON, nullable=True)
    opening_hours = Column(JSON, nullable=True)
    latitude = Column(Float, nullable=True)
    longitude = Column(Float, nullable=True)
    description = Column(Text, nullable=True)
    is_active = Column(Boolean, default=True, nullable=False)