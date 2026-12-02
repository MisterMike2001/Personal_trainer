from fastapi import APIRouter, Depends

from core.database_connection import get_db
from core.tokens import get_current_user_id
from repositories.profile.user_profile_repo import UserProfileRepository
from schemas.profile.user_profile_schema import CreateUserProfile, GetUserProfile, UpdateUserProfile

router = APIRouter()


def get_user_profile_repo(db):
    return UserProfileRepository(db)


@router.get('/user_profile')
def get_user_profile(
    current_user_id: int = Depends(get_current_user_id),
    db=Depends(get_db),
) -> GetUserProfile | None:
    user_profile_repo = get_user_profile_repo(db)
    return user_profile_repo.get_user_profile(current_user_id)


@router.post('/user_profile/add')
def add_user_profile(
    user_profile: CreateUserProfile,
    current_user_id: int = Depends(get_current_user_id),
    db=Depends(get_db),
) -> GetUserProfile:
    user_profile_repo = get_user_profile_repo(db)
    user_profile = user_profile.model_copy(update={'user_id': current_user_id})
    return user_profile_repo.create_user_profile(user_profile)


@router.patch('/user_profile/update')
def update_user_profile(
    user_profile: UpdateUserProfile,
    current_user_id: int = Depends(get_current_user_id),
    db=Depends(get_db),
) -> GetUserProfile | None:
    user_profile_repo = get_user_profile_repo(db)
    user_profile = user_profile.model_copy(update={'user_id': current_user_id})
    return user_profile_repo.update_user_dprofile(user_profile)
