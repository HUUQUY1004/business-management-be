from sqlalchemy.ext.asyncio import AsyncSession

from app.schemas.response import PairToken
from app.schemas.reuqest import RegisterRequest, LoginRequest

# sercurity
from app.core.security import create_access_token, create_refresh_token, hash_password

#repository
import app.repository.user_repository as user_repo

from fastapi import HTTPException

async def register(db: AsyncSession, payload: RegisterRequest) -> PairToken :
    user = await user_repo.get_user_by_email(db, payload.email)
    if user:
        raise HTTPException(status_code=409, detail="Email already exist. Please login")
    encode_password = hash_password(payload.password)
    new_user = await user_repo.create_user(db, payload, encode_password)
    subject: dict = {
        "user_id": str(new_user.id)
    }
    access_token = create_access_token(subject)
    refresh_token = create_refresh_token(subject)
    return PairToken(access_token=access_token, refresh_token=refresh_token)
