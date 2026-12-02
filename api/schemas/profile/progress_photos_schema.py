from datetime import datetime
from pydantic import BaseModel

class ProgressPhotosBase(BaseModel):
    user_id:int
    front : str
    back : str
    left_side : str
    right_side : str


class GetProgressPhotos(ProgressPhotosBase):
    id :int
    recorded_dt : datetime | None
    create_dt : datetime

class CreateProgessPhotos(ProgressPhotosBase):
    user_id: int | None = None

class UpdateProgressPhotos(ProgressPhotosBase):
    pass
