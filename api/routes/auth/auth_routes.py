from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm

from core.database_connection import get_db
from repositories.auth.auth_repo import AuthRepository
from schemas.auth.users_schema import RefreshRequest, TokenResponse, UserLogin

router = APIRouter()


def get_auth_repo(db=Depends(get_db)):
    return AuthRepository(db)


def authenticate(user: UserLogin, auth_repo: AuthRepository):
    try:
        tokens = auth_repo.authenticate_user(user)
    except ValueError as exc:
        raise HTTPException(status_code=401, detail="Invalid email or password") from exc

    if tokens is None:
        raise HTTPException(status_code=401, detail="Invalid email or password")

    return tokens


@router.post("/login", response_model=TokenResponse)
def login(user: UserLogin, auth_repo: AuthRepository = Depends(get_auth_repo)):
    return authenticate(user, auth_repo)


@router.post("/token", response_model=TokenResponse)
def login_for_docs(
    form: OAuth2PasswordRequestForm = Depends(),
    auth_repo: AuthRepository = Depends(get_auth_repo),
):
    user = UserLogin(email=form.username, password=form.password)
    return authenticate(user, auth_repo)


@router.post('/refresh', response_model=TokenResponse)
def refresh_token(
    refresh_token: RefreshRequest,
    auth_repo: AuthRepository = Depends(get_auth_repo),
):
    return auth_repo.refresh_access_token(refresh_token.refresh_token)


@router.post('/logout')
def logout(
    refresh_token: RefreshRequest,
    auth_repo: AuthRepository = Depends(get_auth_repo),
):
    return auth_repo.revoke_refresh_token(refresh_token.refresh_token)
