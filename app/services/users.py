from sqlalchemy.ext.asyncio import AsyncSession
from app.db.queries.users import add_user_if_not_exists

async def register_user(session: AsyncSession, tg_id: int, full_name: str):
    return await add_user_if_not_exists(session, tg_id, full_name)