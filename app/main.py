import asyncio

from app.config import load_config
from app.bot import create_bot, create_dispatcher
from app.db.session import create_engine_and_session, Base
from app.middlewares.db import DbSessionMiddleware
from app.handlers import setup_routers

async def create_tables(engine):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

async def main():
    config = load_config()

    bot = create_bot(config.bot_token)
    dp = create_dispatcher()

    engine, SessionLocal = create_engine_and_session(config.db_url)
    await create_tables(engine)

    dp.update.middleware(DbSessionMiddleware(SessionLocal))
    setup_routers(dp)

    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())