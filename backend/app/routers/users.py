from fastapi import APIRouter, Depends
from backend.app.dependencies import get_current_user
from backend.app.models.user import User
from backend.app.schemas.user import UserProfileResponse

router = APIRouter(
    prefix="/api/v1/users",
    tags=["Users"]
)


@router.get("/me", response_model=UserProfileResponse)
def get_my_profile(
    current_user: User = Depends(get_current_user)
):
    return current_user