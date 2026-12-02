

from datetime import datetime, timedelta, timezone
import hashlib
import secrets


from core.database_connection import settings

import jwt

from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer

bearer_scheme = OAuth2PasswordBearer(tokenUrl="auth/token", auto_error=False)



def create_access_token(user_id:int)->str:
    now = datetime.now(timezone.utc)

    payload = {
        "sub": str(user_id),
        "iat": now,
        "exp": now + timedelta(minutes=15),
        "type": "access"
    }

    return jwt.encode(
        payload, 
        settings.jwt_secret_key, 
        algorithm="HS256"
    )


def create_refresh_token()->str:
    return secrets.token_urlsafe(32)


def hash_refresh_token(token:str)->str:
    return hashlib.sha256(token.encode("utf-8")).hexdigest()


def get_current_user_id(
    token: str | None = Depends(bearer_scheme),
) -> int:
    invalid_token = HTTPException(
        status_code=401,
        detail="Missing or invalid access token",
        headers={"WWW-Authenticate": "Bearer"},
    )

    if not token:
        raise invalid_token

    try:
        payload = jwt.decode(
            token,
            settings.jwt_secret_key,
            algorithms=["HS256"],
            options={"require": ["sub", "exp"]},
        )

        if payload.get("type") != "access":
            raise invalid_token

        return int(payload["sub"])
    except (jwt.InvalidTokenError, ValueError, TypeError) as exc:
        raise invalid_token from exc
