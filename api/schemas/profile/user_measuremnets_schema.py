from pydantic import BaseModel
from datetime import datetime

class UserMeasurementsBase(BaseModel):
    user_id : int
    chest: float | None
    waist:float | None
    hips:float | None
    shoulders: float | None
    arms: float | None
    thighs:float | None
    calves:float | None


class GetUserMeasurements(UserMeasurementsBase):
    id :int
    recorded_dt:datetime
    create_dt: datetime

class CreateUserMeasurements(UserMeasurementsBase):
    user_id: int | None = None

class UpdateUserMeasurements(UserMeasurementsBase):
    pass
