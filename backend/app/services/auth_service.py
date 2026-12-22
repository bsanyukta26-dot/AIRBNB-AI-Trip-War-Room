from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from backend.app.models.user import User
from backend.app.utils.password import hash_password, verify_password
from backend.app.utils.jwt_handler import create_access_token


def register_user(
    db: Session,
    email: str,
    password: str,
    display_name: str,
    budget_ceiling=None
):
    existing_user = db.query(User).filter(
        User.email == email.lower()
    ).first()

    if existing_user:
        return None

    new_user = User(
        email=email.lower(),
        password_hash=hash_password(password),
        display_name=display_name,
        role="viewer",
        budget_ceiling=budget_ceiling
    )

    try:
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        return new_user

    except IntegrityError:
        db.rollback()
        return None


def authenticate_user(db: Session, email: str, password: str):
    user = db.query(User).filter(
        User.email == email.lower()
    ).first()

    if not user:
        return None

    if not user.is_active:
        return None

    if not verify_password(password, user.password_hash):
        return None

    return user


def create_user_token(user: User):
    token_data = {
        "sub": str(user.id),
        "role": user.role
    }

    return create_access_token(token_data)