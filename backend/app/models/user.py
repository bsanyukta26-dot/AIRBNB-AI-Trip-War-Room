
from sqlalchemy import (
    Column,
    Integer,
    String,
    Boolean,
    Numeric,
    DateTime,
    CheckConstraint,
    func
)

from backend.app.db import Base


class User(Base):
    __tablename__ = "users"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    email = Column(
        String(255),
        unique=True,
        index=True,
        nullable=False
    )

    password_hash = Column(
        String(255),
        nullable=False
    )

    display_name = Column(
        String(100),
        nullable=False
    )

    role = Column(
        String(20),
        nullable=False,
        default="viewer"
    )

    budget_ceiling = Column(
        Numeric(10, 2),
        nullable=True
    )

    is_active = Column(
        Boolean,
        default=True,
        nullable=False
    )

    created_at = Column(
        DateTime,
        server_default=func.now(),
        nullable=False
    )

    __table_args__ = (
        CheckConstraint(
            "role IN ('viewer', 'planner', 'leader', 'admin')",
            name="check_user_role"
        ),
    )
