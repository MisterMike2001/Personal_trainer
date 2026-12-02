from pydantic import BaseModel
from datetime import datetime

class UserWeightBase(BaseModel):
    user_id : int
    weight: float


class GetUserWeight(UserWeightBase):
    id :int
    recorded_dt:datetime
    create_dt:datetime

class CreateUserWeight(UserWeightBase):
    user_id: int | None = None

class UpdateUserWeight(UserWeightBase):
    pass
