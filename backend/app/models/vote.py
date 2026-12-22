from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    DateTime,
    ForeignKey,
    UniqueConstraint,
    CheckConstraint,
    func
)
from sqlalchemy.orm import relationship

from backend.app.db import Base


class Vote(Base):
    __tablename__ = "votes"

    id = Column(Integer, primary_key=True, index=True)
    trip_id = Column(Integer, ForeignKey("trips.id"), nullable=False)
    itinerary_item_id = Column(
        Integer,
        ForeignKey("itinerary_items.id"),
        nullable=False
    )
    created_by = Column(Integer, ForeignKey("users.id"), nullable=False)
    title = Column(String(150), nullable=False)
    description = Column(Text, nullable=True)
    status = Column(String(20), nullable=False, default="open")
    expires_at = Column(DateTime, nullable=True)
    created_at = Column(DateTime, server_default=func.now(), nullable=False)
    resolved_at = Column(DateTime, nullable=True)

    __table_args__ = (
        CheckConstraint(
            "status IN ('open', 'closed', 'resolved', 'cancelled')",
            name="check_vote_status"
        ),
    )

    trip = relationship("Trip", backref="votes")
    itinerary_item = relationship("ItineraryItem", backref="votes")
    creator = relationship("User")


class VoteRecord(Base):
    __tablename__ = "vote_records"

    id = Column(Integer, primary_key=True, index=True)
    vote_id = Column(Integer, ForeignKey("votes.id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    choice = Column(String(100), nullable=False)
    created_at = Column(DateTime, server_default=func.now(), nullable=False)

    __table_args__ = (
        UniqueConstraint(
            "vote_id",
            "user_id",
            name="unique_user_vote"
        ),
    )

    vote = relationship("Vote", backref="vote_records")
    user = relationship("User")