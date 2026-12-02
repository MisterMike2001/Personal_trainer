from pydantic import BaseModel
from datetime import datetime

class WorkoutSessionBase(BaseModel):
    user_id:int
    workout_id:int | None = None
    start_dt:datetime
    end_dt:datetime | None = None
    status: str

class GetWorkoutSession(WorkoutSessionBase):
    id:int

class CreateWorkoutSession(WorkoutSessionBase):
    user_id: int | None = None

class UpdateWorkoutSession(WorkoutSessionBase):
    user_id: int | None = None
    id:int
