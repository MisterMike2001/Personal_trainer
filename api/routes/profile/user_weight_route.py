from fastapi import APIRouter, Depends

from core.database_connection import get_db
from core.tokens import get_current_user_id
from repositories.profile.user_weight_repo import UserWeightReporitory
from schemas.profile.user_weight_schem import CreateUserWeight, GetUserWeight

router = APIRouter()


def get_user_weight_repo(db):
    return UserWeightReporitory(db)


@router.get('/user_weight')
def get_user_weights(
    current_user_id: int = Depends(get_current_user_id),
    db=Depends(get_db),
) -> list[GetUserWeight]:
    user_weight_repo = get_user_weight_repo(db)
    return user_weight_repo.get_user_weights(current_user_id)


@router.post('/user_weight/add')
def add_user_weight(
    user_weight: CreateUserWeight,
    current_user_id: int = Depends(get_current_user_id),
    db=Depends(get_db),
) -> GetUserWeight:
    user_weight_repo = get_user_weight_repo(db)
    user_weight = user_weight.model_copy(update={'user_id': current_user_id})
    return user_weight_repo.create_user_weight(user_weight)


@router.get('/user_weight/latest')
def get_latest_user_weight(
    current_user_id: int = Depends(get_current_user_id),
    db=Depends(get_db),
) -> GetUserWeight | None:
    user_weight_repo = get_user_weight_repo(db)
    return user_weight_repo.get_latest_user_weight(current_user_id)
