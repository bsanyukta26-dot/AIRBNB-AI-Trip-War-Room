from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime,
    ForeignKey,
    Numeric,
    func
)
from sqlalchemy.orm import relationship

from backend.app.db import Base


class Interaction(Base):
    __tablename__ = "interactions"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    venue_id = Column(Integer, ForeignKey("venues.id"), nullable=True)
    itinerary_item_id = Column(
        Integer,
        ForeignKey("itinerary_items.id"),
        nullable=True
    )
    interaction_type = Column(String(30), nullable=False)
    rating = Column(Numeric(3, 2), nullable=True)
    created_at = Column(DateTime, server_default=func.now(), nullable=False)

    user = relationship("User")
    venue = relationship("Venue")
    itinerary_item = relationship("ItineraryItem")