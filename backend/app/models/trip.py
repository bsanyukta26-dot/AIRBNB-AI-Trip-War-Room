
from sqlalchemy import (
    Column,
    Integer,
    String,
    Numeric,
    Date,
    DateTime,
    ForeignKey,
    CheckConstraint,
    func
)
from sqlalchemy.orm import relationship

from backend.app.db import Base


class Trip(Base):
    __tablename__ = "trips"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    title = Column(
        String(150),
        nullable=False
    )

    destination = Column(
        String(150),
        nullable=False,
        index=True
    )

    start_date = Column(
        Date,
        nullable=False
    )

    end_date = Column(
        Date,
        nullable=False
    )

    total_budget = Column(
        Numeric(12, 2),
        nullable=False
    )

    max_participants = Column(
        Integer,
        nullable=False,
        default=10
    )

    invitation_code = Column(
        String(50),
        unique=True,
        index=True,
        nullable=False
    )

    status = Column(
        String(20),
        nullable=False,
        default="planning"
    )

    leader_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False
    )

    created_at = Column(
        DateTime,
        server_default=func.now(),
        nullable=False
    )

    __table_args__ = (
        CheckConstraint(
            "end_date >= start_date",
            name="check_trip_dates"
        ),
        CheckConstraint(
            "total_budget > 0",
            name="check_trip_budget"
        ),
        CheckConstraint(
            "max_participants > 0",
            name="check_trip_participants"
        ),
        CheckConstraint(
            "status IN ('planning', 'active', 'completed', 'cancelled')",
            name="check_trip_status"
        ),
    )

    leader = relationship(
        "User",
        foreign_keys=[leader_id]
    )
