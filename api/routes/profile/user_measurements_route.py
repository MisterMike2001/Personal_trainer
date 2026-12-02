from fastapi import APIRouter, Depends

from schemas.profile.user_measuremnets_schema import GetUserMeasurements,CreateUserMeasurements
from core.database_connection import get_db
from core.tokens import get_current_user_id
from repositories.profile.user_measurements_repo import UserMeasurementsRepository

router = APIRouter()


def get_user_measurements_repo(db):
    return UserMeasurementsRepository(db)


@router.get('/user_measurements')
def get_user_measurements(
    current_user_id: int = Depends(get_current_user_id),
    db=Depends(get_db),
) -> list[GetUserMeasurements]:
    user_measurements_repo = get_user_measurements_repo(db)
    return user_measurements_repo.get_user_measurements(current_user_id)


@router.post('/user_measurements/add')
def add_user_measurement(
    user_measurement: CreateUserMeasurements,
    current_user_id: int = Depends(get_current_user_id),
    db=Depends(get_db),
) -> GetUserMeasurements:
    user_measurements_repo = get_user_measurements_repo(db)
    user_measurement = user_measurement.model_copy(update={'user_id': current_user_id})
    return user_measurements_repo.create_user_measurements(user_measurement)


@router.get('/user_measurements/latest')
def get_latest_user_measurement(
    current_user_id: int = Depends(get_current_user_id),
    db=Depends(get_db),
) -> GetUserMeasurements | None:
    user_measurements_repo = get_user_measurements_repo(db)
    return user_measurements_repo.get_latest_user_measurements(current_user_id)
