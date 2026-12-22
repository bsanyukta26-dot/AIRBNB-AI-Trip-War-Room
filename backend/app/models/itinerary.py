from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    DateTime,
    Date,
    Time,
    Numeric,
    ForeignKey,
    CheckConstraint,
    func
)
from sqlalchemy.orm import relationship

from backend.app.db import Base


class ItineraryItem(Base):
    __tablename__ = "itinerary_items"

    id = Column(Integer, primary_key=True, index=True)
    trip_id = Column(Integer, ForeignKey("trips.id"), nullable=False)
    venue_id = Column(Integer, ForeignKey("venues.id"), nullable=True)
    title = Column(String(150), nullable=False)
    description = Column(Text, nullable=True)
    activity_date = Column(Date, nullable=False)
    start_time = Column(Time, nullable=False)
    end_time = Column(Time, nullable=False)
    estimated_cost = Column(Numeric(10, 2), nullable=False, default=0)
    position = Column(Integer, nullable=False, default=0)
    position_version = Column(Integer, nullable=False, default=1)
    status = Column(String(20), nullable=False, default="drafting")
    created_by = Column(Integer, ForeignKey("users.id"), nullable=False)
    created_at = Column(DateTime, server_default=func.now(), nullable=False)
    updated_at = Column(
        DateTime,
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False
    )

    __table_args__ = (
        CheckConstraint(
            "end_time > start_time",
            name="check_itinerary_time"
        ),
        CheckConstraint(
            "estimated_cost >= 0",
            name="check_itinerary_cost"
        ),
        CheckConstraint(
            "position >= 0",
            name="check_itinerary_position"
        ),
        CheckConstraint(
            "position_version > 0",
            name="check_position_version"
        ),
        CheckConstraint(
            "status IN ('drafting', 'voting', 'locked')",
            name="check_itinerary_status"
        ),
    )

    trip = relationship("Trip", backref="itinerary_items")
    venue = relationship("Venue")
    creator = relationship("User")