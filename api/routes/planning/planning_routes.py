from fastapi import APIRouter, Depends, HTTPException

from core.database_connection import get_db
from core.tokens import get_current_user_id
from models.planning.workout_plan_model import WorkoutPlan
from models.planning.workout_model import Workout
from models.planning.workout_exercises_model import WorkoutExercise
from repositories.auth.user_repo import UserRepository
from repositories.planning.equipment_repo import EquipmentRepository
from schemas.planning.equipment_schema import CreateEquipment, GetEquipment, UpdateEquipment
from repositories.planning.exercises_repo import ExerciseRepository
from schemas.planning.exercises_schema import CreateExercise, GetExercise, UpdateExercise
from repositories.planning.muscle_groups_repo import MuscleGroupRepository
from schemas.planning.muscle_groups_schema import CreateMuscleGroup, GetMuscleGroup, UpdateMuscleGroup
from repositories.planning.exercise_muscle_group_repo import ExerciseMuscleGroupRepository
from schemas.planning.exercise_muscle_group_schema import CreateExerciseMuscleGroup, GetExerciseMuscleGroup, UpdateExerciseMuscleGroup
from repositories.planning.workout_plan_repo import WorkoutPlanRepository
from schemas.planning.workout_plan_schema import CreateWorkoutPlan, GetWorkoutPlan, UpdateWorkoutPlan
from repositories.planning.workout_repo import WorkoutRepository
from schemas.planning.workout_schema import CreateWorkout, GetWorkout, UpdateWorkout
from repositories.planning.workout_exercises_repo import WorkoutExerciseRepository
from schemas.planning.workout_exercises_schema import CreateWorkoutExercise, GetWorkoutExercise, UpdateWorkoutExercise
from repositories.planning.workout_muscle_groups_repo import WorkoutMuscleGroupRepository
from schemas.planning.workout_muscle_groups_schema import CreateWorkoutMuscleGroup, GetWorkoutMuscleGroup, UpdateWorkoutMuscleGroup
from repositories.planning.workout_exercise_set_repo import WorkoutExerciseSetRepository
from schemas.planning.workout_exercise_set_schema import CreateWorkoutExerciseSet, GetWorkoutExerciseSet, UpdateWorkoutExerciseSet

router = APIRouter()


def require_admin(db, user_id):
    user = UserRepository(db).get_user_by_id(user_id)
    if user is None or not user.is_admin:
        raise HTTPException(status_code=403, detail="Administrator access required")


def get_owned_workout_plan(db, workout_plan_id, user_id):
    workout_plan = db.query(WorkoutPlan).filter(
        WorkoutPlan.id == workout_plan_id, WorkoutPlan.user_id == user_id
    ).first()
    if workout_plan is None:
        raise HTTPException(status_code=404, detail="Workout plan not found")


def get_owned_workout(db, workout_id, user_id):
    workout = db.query(Workout).filter(Workout.id == workout_id).first()
    if workout is None:
        raise HTTPException(status_code=404, detail="Workout not found")
    get_owned_workout_plan(db, workout.workout_plan_id, user_id)


def get_owned_workout_exercise(db, workout_exercise_id, user_id):
    workout_exercise = db.query(WorkoutExercise).filter(WorkoutExercise.id == workout_exercise_id).first()
    if workout_exercise is None:
        raise HTTPException(status_code=404, detail="Workout exercise not found")
    get_owned_workout(db, workout_exercise.workout_id, user_id)


def get_equipment_repo(db):
    return EquipmentRepository(db)


@router.get('/equipment')
def get_equipment(
    current_user_id: int = Depends(get_current_user_id),
    db=Depends(get_db),
) -> list[GetEquipment]:
    equipment_repo = get_equipment_repo(db)
    return equipment_repo.get_equipment()


@router.post('/equipment/add')
def add_equipment(
    equipment: CreateEquipment,
    current_user_id: int = Depends(get_current_user_id),
    db=Depends(get_db),
) -> GetEquipment:
    require_admin(db, current_user_id)
    equipment_repo = get_equipment_repo(db)
    return equipment_repo.create_equipment(equipment)


@router.patch('/equipment/update')
def update_equipment(
    equipment: UpdateEquipment,
    current_user_id: int = Depends(get_current_user_id),
    db=Depends(get_db),
) -> GetEquipment | None:
    require_admin(db, current_user_id)
    equipment_repo = get_equipment_repo(db)
    return equipment_repo.update_equipment(equipment)


def get_exercises_repo(db):
    return ExerciseRepository(db)


@router.get('/exercises')
def get_exercises(
    current_user_id: int = Depends(get_current_user_id),
    db=Depends(get_db),
) -> list[GetExercise]:
    exercises_repo = get_exercises_repo(db)
    return exercises_repo.get_exercises()


@router.post('/exercises/add')
def add_exercise(
    exercise: CreateExercise,
    current_user_id: int = Depends(get_current_user_id),
    db=Depends(get_db),
) -> GetExercise:
    require_admin(db, current_user_id)
    exercises_repo = get_exercises_repo(db)
    return exercises_repo.create_exercise(exercise)


@router.patch('/exercises/update')
def update_exercise(
    exercise: UpdateExercise,
    current_user_id: int = Depends(get_current_user_id),
    db=Depends(get_db),
) -> GetExercise | None:
    require_admin(db, current_user_id)
    exercises_repo = get_exercises_repo(db)
    return exercises_repo.update_exercise(exercise)


def get_muscle_groups_repo(db):
    return MuscleGroupRepository(db)


@router.get('/muscle_groups')
def get_muscle_groups(
    current_user_id: int = Depends(get_current_user_id),
    db=Depends(get_db),
) -> list[GetMuscleGroup]:
    muscle_groups_repo = get_muscle_groups_repo(db)
    return muscle_groups_repo.get_muscle_groups()


@router.post('/muscle_groups/add')
def add_muscle_group(
    muscle_group: CreateMuscleGroup,
    current_user_id: int = Depends(get_current_user_id),
    db=Depends(get_db),
) -> GetMuscleGroup:
    require_admin(db, current_user_id)
    muscle_groups_repo = get_muscle_groups_repo(db)
    return muscle_groups_repo.create_muscle_group(muscle_group)


@router.patch('/muscle_groups/update')
def update_muscle_group(
    muscle_group: UpdateMuscleGroup,
    current_user_id: int = Depends(get_current_user_id),
    db=Depends(get_db),
) -> GetMuscleGroup | None:
    require_admin(db, current_user_id)
    muscle_groups_repo = get_muscle_groups_repo(db)
    return muscle_groups_repo.update_muscle_group(muscle_group)


def get_exercise_muscle_group_repo(db):
    return ExerciseMuscleGroupRepository(db)


@router.get('/exercise_muscle_groups')
def get_exercise_muscle_groups(
    exercise_id: int,
    current_user_id: int = Depends(get_current_user_id),
    db=Depends(get_db),
) -> list[GetExerciseMuscleGroup]:
    exercise_muscle_group_repo = get_exercise_muscle_group_repo(db)
    return exercise_muscle_group_repo.get_exercise_muscle_groups(exercise_id)


@router.post('/exercise_muscle_groups/add')
def add_exercise_muscle_group(
    exercise_muscle_group: CreateExerciseMuscleGroup,
    current_user_id: int = Depends(get_current_user_id),
    db=Depends(get_db),
) -> GetExerciseMuscleGroup:
    require_admin(db, current_user_id)
    exercise_muscle_group_repo = get_exercise_muscle_group_repo(db)
    return exercise_muscle_group_repo.create_exercise_muscle_group(exercise_muscle_group)


@router.patch('/exercise_muscle_groups/update')
def update_exercise_muscle_group(
    exercise_muscle_group: UpdateExerciseMuscleGroup,
    current_user_id: int = Depends(get_current_user_id),
    db=Depends(get_db),
) -> GetExerciseMuscleGroup | None:
    require_admin(db, current_user_id)
    exercise_muscle_group_repo = get_exercise_muscle_group_repo(db)
    return exercise_muscle_group_repo.update_exercise_muscle_group(exercise_muscle_group)


def get_workout_plan_repo(db):
    return WorkoutPlanRepository(db)


@router.get('/workout_plans')
def get_workout_plans(
    current_user_id: int = Depends(get_current_user_id),
    db=Depends(get_db),
) -> list[GetWorkoutPlan]:
    workout_plan_repo = get_workout_plan_repo(db)
    return workout_plan_repo.get_workout_plans(current_user_id)


@router.post('/workout_plans/add')
def add_workout_plan(
    workout_plan: CreateWorkoutPlan,
    current_user_id: int = Depends(get_current_user_id),
    db=Depends(get_db),
) -> GetWorkoutPlan:
    workout_plan_repo = get_workout_plan_repo(db)
    workout_plan = workout_plan.model_copy(update={'user_id': current_user_id})
    return workout_plan_repo.create_workout_plan(workout_plan)


@router.patch('/workout_plans/update')
def update_workout_plan(
    workout_plan: UpdateWorkoutPlan,
    current_user_id: int = Depends(get_current_user_id),
    db=Depends(get_db),
) -> GetWorkoutPlan | None:
    get_owned_workout_plan(db, workout_plan.id, current_user_id)
    workout_plan_repo = get_workout_plan_repo(db)
    workout_plan = workout_plan.model_copy(update={'user_id': current_user_id})
    return workout_plan_repo.update_workout_plan(workout_plan)


def get_workout_repo(db):
    return WorkoutRepository(db)


@router.get('/workouts')
def get_workouts(
    workout_plan_id: int,
    current_user_id: int = Depends(get_current_user_id),
    db=Depends(get_db),
) -> list[GetWorkout]:
    get_owned_workout_plan(db, workout_plan_id, current_user_id)
    workout_repo = get_workout_repo(db)
    return workout_repo.get_workouts(workout_plan_id)


@router.post('/workouts/add')
def add_workout(
    workout: CreateWorkout,
    current_user_id: int = Depends(get_current_user_id),
    db=Depends(get_db),
) -> GetWorkout:
    get_owned_workout_plan(db, workout.workout_plan_id, current_user_id)
    workout_repo = get_workout_repo(db)
    return workout_repo.create_workout(workout)


@router.patch('/workouts/update')
def update_workout(
    workout: UpdateWorkout,
    current_user_id: int = Depends(get_current_user_id),
    db=Depends(get_db),
) -> GetWorkout | None:
    get_owned_workout_plan(db, workout.workout_plan_id, current_user_id)
    workout_repo = get_workout_repo(db)
    return workout_repo.update_workout(workout)


def get_workout_exercises_repo(db):
    return WorkoutExerciseRepository(db)


@router.get('/workout_exercises')
def get_workout_exercises(
    workout_id: int,
    current_user_id: int = Depends(get_current_user_id),
    db=Depends(get_db),
) -> list[GetWorkoutExercise]:
    get_owned_workout(db, workout_id, current_user_id)
    workout_exercises_repo = get_workout_exercises_repo(db)
    return workout_exercises_repo.get_workout_exercises(workout_id)


@router.post('/workout_exercises/add')
def add_workout_exercise(
    workout_exercise: CreateWorkoutExercise,
    current_user_id: int = Depends(get_current_user_id),
    db=Depends(get_db),
) -> GetWorkoutExercise:
    get_owned_workout(db, workout_exercise.workout_id, current_user_id)
    workout_exercises_repo = get_workout_exercises_repo(db)
    return workout_exercises_repo.create_workout_exercise(workout_exercise)


@router.patch('/workout_exercises/update')
def update_workout_exercise(
    workout_exercise: UpdateWorkoutExercise,
    current_user_id: int = Depends(get_current_user_id),
    db=Depends(get_db),
) -> GetWorkoutExercise | None:
    get_owned_workout(db, workout_exercise.workout_id, current_user_id)
    workout_exercises_repo = get_workout_exercises_repo(db)
    return workout_exercises_repo.update_workout_exercise(workout_exercise)


def get_workout_muscle_groups_repo(db):
    return WorkoutMuscleGroupRepository(db)


@router.get('/workout_muscle_groups')
def get_workout_muscle_groups(
    workout_id: int,
    current_user_id: int = Depends(get_current_user_id),
    db=Depends(get_db),
) -> list[GetWorkoutMuscleGroup]:
    get_owned_workout(db, workout_id, current_user_id)
    workout_muscle_groups_repo = get_workout_muscle_groups_repo(db)
    return workout_muscle_groups_repo.get_workout_muscle_groups(workout_id)


@router.post('/workout_muscle_groups/add')
def add_workout_muscle_group(
    workout_muscle_group: CreateWorkoutMuscleGroup,
    current_user_id: int = Depends(get_current_user_id),
    db=Depends(get_db),
) -> GetWorkoutMuscleGroup:
    get_owned_workout(db, workout_muscle_group.workout_id, current_user_id)
    workout_muscle_groups_repo = get_workout_muscle_groups_repo(db)
    return workout_muscle_groups_repo.create_workout_muscle_group(workout_muscle_group)


@router.patch('/workout_muscle_groups/update')
def update_workout_muscle_group(
    workout_muscle_group: UpdateWorkoutMuscleGroup,
    current_user_id: int = Depends(get_current_user_id),
    db=Depends(get_db),
) -> GetWorkoutMuscleGroup | None:
    get_owned_workout(db, workout_muscle_group.workout_id, current_user_id)
    workout_muscle_groups_repo = get_workout_muscle_groups_repo(db)
    return workout_muscle_groups_repo.update_workout_muscle_group(workout_muscle_group)


def get_workout_exercise_set_repo(db):
    return WorkoutExerciseSetRepository(db)


@router.get('/workout_exercise_sets')
def get_workout_exercise_sets(
    workout_exercise_id: int,
    current_user_id: int = Depends(get_current_user_id),
    db=Depends(get_db),
) -> list[GetWorkoutExerciseSet]:
    get_owned_workout_exercise(db, workout_exercise_id, current_user_id)
    workout_exercise_set_repo = get_workout_exercise_set_repo(db)
    return workout_exercise_set_repo.get_workout_exercise_sets(workout_exercise_id)


@router.post('/workout_exercise_sets/add')
def add_workout_exercise_set(
    workout_exercise_set: CreateWorkoutExerciseSet,
    current_user_id: int = Depends(get_current_user_id),
    db=Depends(get_db),
) -> GetWorkoutExerciseSet:
    get_owned_workout_exercise(db, workout_exercise_set.workout_exercise_id, current_user_id)
    workout_exercise_set_repo = get_workout_exercise_set_repo(db)
    return workout_exercise_set_repo.create_workout_exercise_set(workout_exercise_set)


@router.patch('/workout_exercise_sets/update')
def update_workout_exercise_set(
    workout_exercise_set: UpdateWorkoutExerciseSet,
    current_user_id: int = Depends(get_current_user_id),
    db=Depends(get_db),
) -> GetWorkoutExerciseSet | None:
    get_owned_workout_exercise(db, workout_exercise_set.workout_exercise_id, current_user_id)
    workout_exercise_set_repo = get_workout_exercise_set_repo(db)
    return workout_exercise_set_repo.update_workout_exercise_set(workout_exercise_set)
