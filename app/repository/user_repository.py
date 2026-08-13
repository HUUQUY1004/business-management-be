import uuid
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.user import User
from app.schemas.reuqest import RegisterRequest, LoginRequest


async def get_user_by_id(db: AsyncSession, user_id: uuid.UUID) -> User | None:
    return await db.get(User, user_id) # using for primary key

async def get_user_by_email(db: AsyncSession, email: str) -> User | None:
    result = await db.execute(select(User).where(User.email == email.lower()))
    # result is a Result not User, scalar look like get the fisrt of item
    #  0 record -> None, 1-> User, >1 -> raise exception
    return result.scalar_one_or_none()

async def get_list_user(db: AsyncSession, skip: int = 0, limit: int = 20) -> list[User]:
    results = await db.execute(select(User).order_by(User.created_at.desc()).offset(skip).limit(limit))
    # scalars() -> tat ca User; scalar() chi lay cot dau cua dong dau
    return list(results.scalars().all())

async def create_user(db: AsyncSession, payload: RegisterRequest, hashed_password: str) -> User:
    user = User(
        email = payload.email.lower().strip(),
        full_name = payload.full_name,
        phone_number = payload.phone_number,
        address = payload.address,
        hashed_password = hashed_password
    )
    db.add(user)
    await db.commit()
    await db.refresh(user) # query record from database again and update in Python
    return user

async def get_user_by_email_password(db: AsyncSession, email: str, hashed_passord) -> User: 
    result =  await db.execute(select(User).where(User.email == email and User.hashed_password == hashed_passord ))
    return result.scalar_one_or_none()