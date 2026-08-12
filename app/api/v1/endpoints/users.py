import uuid

from fastapi import APIRouter, HTTPException, Query, status

from app.api.deps import CurrentSuperuser, CurrentUser, DbSession
from app.crud import user as user_crud
from app.schemas.response import UserRead, UserUpdate

router = APIRouter(prefix="/users", tags=["users"])


@router.get("", response_model=list[UserRead])
async def list_users(
    db: DbSession,
    _: CurrentSuperuser,
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=200),
) -> list[UserRead]:
    users = await user_crud.list_users(db, skip=skip, limit=limit)
    return [UserRead.model_validate(u) for u in users]


@router.patch("/me", response_model=UserRead)
async def update_me(payload: UserUpdate, db: DbSession, current_user: CurrentUser) -> UserRead:
    user = await user_crud.update(db, current_user, payload)
    return UserRead.model_validate(user)


@router.get("/{user_id}", response_model=UserRead)
async def get_user(user_id: uuid.UUID, db: DbSession, _: CurrentSuperuser) -> UserRead:
    user = await user_crud.get(db, user_id)
    if user is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return UserRead.model_validate(user)
