from typing import Optional
from pydantic import BaseModel, ConfigDict


class UserProfileResponse(BaseModel):
    id: int
    email: str
    display_name: str
    role: str
    budget_ceiling: Optional[float] = None
    is_active: bool

    model_config = ConfigDict(from_attributes=True)