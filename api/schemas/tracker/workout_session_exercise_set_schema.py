from pydantic import BaseModel
from datetime import datetime

class WorkoutSessionExerciseSetBase(BaseModel):
    workout_session_exercise_id : int
    set_no :int
    reps_completed :int | None = None
    weight :float | None = None
    rpe :float | None = None
    rest_seconds :int | None = None
    completed_dt :datetime | None = None

class GetWorkoutSessionExerciseSet(WorkoutSessionExerciseSetBase):
    id:int


class CreateWorkoutSessionExerciseSet(WorkoutSessionExerciseSetBase):
    pass


class UpdateWorkoutSessionExerciseSet(WorkoutSessionExerciseSetBase):
    pass
