import uuid
from typing import Annotated

import jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.security import decode_token
from app.repository import user_repository
from app.db.session import get_db
from app.models.user import User

bearer_scheme = HTTPBearer(auto_error=False)

DbSession = Annotated[AsyncSession, Depends(get_db)]

_CREDENTIALS_ERROR = HTTPException(
    status_code=status.HTTP_401_UNAUTHORIZED,
    detail="Could not validate credentials",
    headers={"WWW-Authenticate": "Bearer"},
)


async def get_current_user(
    db: DbSession,
    credentials: Annotated[HTTPAuthorizationCredentials | None, Depends(bearer_scheme)],
) -> User:
    if credentials is None:
        raise _CREDENTIALS_ERROR

    try:
        payload = decode_token(credentials.credentials, expected_type="access")
        # create_access_token nhan subject la dict -> sub = {"user_id": "<uuid>"}
        user_id = uuid.UUID(payload["sub"]["user_id"])
    except (jwt.InvalidTokenError, ValueError, TypeError, KeyError) as exc:
        raise _CREDENTIALS_ERROR from exc

    user = await user_repository.get_user_by_id(db, user_id)
    if user is None:
        raise _CREDENTIALS_ERROR
    if not user.is_active:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Inactive user")
    return user

# create alias 
# Now we can user current_user: CurrentUser in controller not Depends(get_current_user)
#  Flow: HTTP request -> FastAPI -> Route (need User ?) => CurrentUser = Annotated[User, Depends(get_current_user)] -> .....
CurrentUser = Annotated[User, Depends(get_current_user)]


async def get_current_admin(current_user: CurrentUser) -> User:
    if current_user.role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN, detail="Not enough privileges"
        )
    return current_user


CurrentAdmin = Annotated[User, Depends(get_current_admin)]
