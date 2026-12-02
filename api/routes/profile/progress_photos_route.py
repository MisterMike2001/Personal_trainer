from fastapi import APIRouter, Depends

from schemas.profile.progress_photos_schema import CreateProgessPhotos, GetProgressPhotos
from core.database_connection import get_db
from core.tokens import get_current_user_id
from repositories.profile.progress_photos_repo import PregressPhotosRepository

router = APIRouter()


def get_progress_photos_repo(db):
    return PregressPhotosRepository(db)


@router.get('/progress_photos')
def get_progress_photo(
    current_user_id: int = Depends(get_current_user_id),
    db=Depends(get_db),
) -> list[GetProgressPhotos]:
    progress_photos_repo = get_progress_photos_repo(db)
    return progress_photos_repo.get_progress_photos(current_user_id)


@router.post('/progress_photos/add')
def add_progress_photo(
    progress_photo: CreateProgessPhotos,
    current_user_id: int = Depends(get_current_user_id),
    db=Depends(get_db),
) -> GetProgressPhotos:
    progress_photos_repo = get_progress_photos_repo(db)
    progress_photo = progress_photo.model_copy(update={'user_id': current_user_id})
    return progress_photos_repo.create_progress_photos(progress_photo)


@router.get('/progress_photos/latest')
def get_latest_progress_photo(
    current_user_id: int = Depends(get_current_user_id),
    db=Depends(get_db),
) -> GetProgressPhotos | None:
    progress_photos_repo = get_progress_photos_repo(db)
    return progress_photos_repo.get_latest_progress_photos(current_user_id)
