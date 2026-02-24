from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.models import User

async def get_user_by_tg_id(session: AsyncSession, tg_id: int) -> User | None:
    result = await session.execute(select(User).where(User.tg_id == tg_id))
    return result.scalar_one_or_none()

async def add_user_if_not_exists(session: AsyncSession, tg_id: int, full_name: str) -> User:
    user = await get_user_by_tg_id(session, tg_id)
    if user:
        return user

    user = User(tg_id=tg_id, full_name=full_name or "")
    session.add(user)
    await session.commit()
    return user