
from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime,
    ForeignKey,
    UniqueConstraint,
    CheckConstraint,
    func
)
from sqlalchemy.orm import relationship

from backend.app.db import Base


class TripMembership(Base):
    __tablename__ = "trip_memberships"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    trip_id = Column(
        Integer,
        ForeignKey("trips.id"),
        nullable=False
    )

    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False
    )

    role = Column(
        String(20),
        nullable=False,
        default="viewer"
    )

    joined_at = Column(
        DateTime,
        server_default=func.now(),
        nullable=False
    )

    __table_args__ = (
        UniqueConstraint(
            "trip_id",
            "user_id",
            name="unique_trip_membership"
        ),
        CheckConstraint(
            "role IN ('viewer', 'planner', 'leader')",
            name="check_membership_role"
        ),
    )

    trip = relationship(
        "Trip",
        backref="memberships"
    )

    user = relationship(
        "User",
        backref="trip_memberships"
    )
