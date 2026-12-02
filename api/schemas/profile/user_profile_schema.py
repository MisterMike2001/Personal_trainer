from pydantic import BaseModel
from datetime import date, datetime

class UserProfileBase(BaseModel):
    user_id : int
    gender:str | None
    date_of_birth: date | None
    height:float


class GetUserProfile(UserProfileBase):
    id :int
    create_dt: datetime

class CreateUserProfile(UserProfileBase):
    user_id: int | None = None

class UpdateUserProfile(UserProfileBase):
    user_id: int | None = None
