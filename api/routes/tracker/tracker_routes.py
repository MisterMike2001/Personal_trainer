from fastapi import APIRouter, Depends, HTTPException

from core.database_connection import get_db
from core.tokens import get_current_user_id
from routes.planning.planning_routes import get_owned_workout, get_owned_workout_exercise
from models.tracker.workout_session_model import WorkoutSession
from models.tracker.workout_session_exercise_model import WorkoutSessionExercise
from repositories.tracker.workout_session_repo import WorkoutSessionRepository
from schemas.tracker.workout_session_schema import CreateWorkoutSession, GetWorkoutSession, UpdateWorkoutSession
from repositories.tracker.workout_session_exercises_repo import WorkoutSessionExerciseRepository
from schemas.tracker.workout_session_exercises_schema import CreateWorkoutSessionExercises, GetWorkoutSessionExercises
from repositories.tracker.workout_session_exercise_set_repo import WorkoutSessionExerciseSetRepository
from schemas.tracker.workout_session_exercise_set_schema import CreateWorkoutSessionExerciseSet, GetWorkoutSessionExerciseSet

router = APIRouter()


def get_owned_workout_session(db, workout_session_id, user_id):
    workout_session = db.query(WorkoutSession).filter(
        WorkoutSession.id == workout_session_id, WorkoutSession.user_id == user_id
    ).first()
    if workout_session is None:
        raise HTTPException(status_code=404, detail="Workout session not found")
    return workout_session


def get_owned_workout_session_exercise(db, workout_session_exercise_id, user_id):
    exercise = db.query(WorkoutSessionExercise).filter(
        WorkoutSessionExercise.id == workout_session_exercise_id
    ).first()
    if exercise is None:
        raise HTTPException(status_code=404, detail="Workout session exercise not found")
    get_owned_workout_session(db, exercise.workout_session_id, user_id)


def get_workout_session_repo(db):
    return WorkoutSessionRepository(db)


@router.get('/workout_sessions')
def get_workout_sessions(
    current_user_id: int = Depends(get_current_user_id),
    db=Depends(get_db),
) -> list[GetWorkoutSession]:
    workout_session_repo = get_workout_session_repo(db)
    return workout_session_repo.get_workout_sessions(current_user_id)


@router.post('/workout_sessions/add')
def add_workout_session(
    workout_session: CreateWorkoutSession,
    current_user_id: int = Depends(get_current_user_id),
    db=Depends(get_db),
) -> GetWorkoutSession:
    workout_session_repo = get_workout_session_repo(db)
    if workout_session.workout_id is not None:
        get_owned_workout(db, workout_session.workout_id, current_user_id)
    workout_session = workout_session.model_copy(update={'user_id': current_user_id})
    return workout_session_repo.create_workout_session(workout_session)


@router.patch('/workout_sessions/update')
def update_workout_session(
    workout_session: UpdateWorkoutSession,
    current_user_id: int = Depends(get_current_user_id),
    db=Depends(get_db),
) -> GetWorkoutSession | None:
    get_owned_workout_session(db, workout_session.id, current_user_id)
    if workout_session.workout_id is not None:
        get_owned_workout(db, workout_session.workout_id, current_user_id)
    workout_session_repo = get_workout_session_repo(db)
    workout_session = workout_session.model_copy(update={'user_id': current_user_id})
    return workout_session_repo.update_workout_session(workout_session)


def get_workout_session_exercises_repo(db):
    return WorkoutSessionExerciseRepository(db)


@router.get('/workout_session_exercises')
def get_workout_session_exercises(
    workout_session_id: int,
    current_user_id: int = Depends(get_current_user_id),
    db=Depends(get_db),
) -> list[GetWorkoutSessionExercises]:
    get_owned_workout_session(db, workout_session_id, current_user_id)
    workout_session_exercises_repo = get_workout_session_exercises_repo(db)
    return workout_session_exercises_repo.get_workout_session_exercises(workout_session_id)


@router.post('/workout_session_exercises/add')
def add_workout_session_exercise(
    workout_session_exercise: CreateWorkoutSessionExercises,
    current_user_id: int = Depends(get_current_user_id),
    db=Depends(get_db),
) -> GetWorkoutSessionExercises:
    get_owned_workout_session(db, workout_session_exercise.workout_session_id, current_user_id)
    if workout_session_exercise.workout_exercise_id is not None:
        get_owned_workout_exercise(db, workout_session_exercise.workout_exercise_id, current_user_id)
    workout_session_exercises_repo = get_workout_session_exercises_repo(db)
    return workout_session_exercises_repo.create_workout_session_exercise(workout_session_exercise)


def get_workout_session_exercise_set_repo(db):
    return WorkoutSessionExerciseSetRepository(db)


@router.get('/workout_session_exercise_sets')
def get_workout_session_exercise_sets(
    workout_session_exercise_id: int,
    current_user_id: int = Depends(get_current_user_id),
    db=Depends(get_db),
) -> list[GetWorkoutSessionExerciseSet]:
    get_owned_workout_session_exercise(db, workout_session_exercise_id, current_user_id)
    workout_session_exercise_set_repo = get_workout_session_exercise_set_repo(db)
    return workout_session_exercise_set_repo.get_workout_session_exercise_sets(workout_session_exercise_id)


@router.post('/workout_session_exercise_sets/add')
def add_workout_session_exercise_set(
    workout_session_exercise_set: CreateWorkoutSessionExerciseSet,
    current_user_id: int = Depends(get_current_user_id),
    db=Depends(get_db),
) -> GetWorkoutSessionExerciseSet:
    get_owned_workout_session_exercise(db, workout_session_exercise_set.workout_session_exercise_id, current_user_id)
    workout_session_exercise_set_repo = get_workout_session_exercise_set_repo(db)
    return workout_session_exercise_set_repo.create_workout_session_exercise_set(workout_session_exercise_set)
