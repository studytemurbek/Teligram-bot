from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message
from sqlalchemy.ext.asyncio import AsyncSession

from app.services.users import register_user

router = Router()

@router.message(CommandStart())
async def cmd_start(message: Message, db: AsyncSession):
    tg_id = message.from_user.id
    full_name = message.from_user.full_name

    await register_user(db, tg_id, full_name)

    await message.answer(
        f"Привет, {full_name}!\n"
        "✅ Ты сохранён в базе.\n"
        "Напиши любое сообщение."
    )