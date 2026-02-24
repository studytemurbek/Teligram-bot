from dataclasses import dataclass
import os
from dotenv import load_dotenv

load_dotenv()

@dataclass(frozen=True)
class Config:
    bot_token: str
    db_url: str

def load_config() -> Config:
    token = os.getenv("BOT_TOKEN", "")
    db_url = os.getenv("DB_URL", "sqlite+aiosqlite:///./bot.db")
    if not token:
        raise RuntimeError("BOT_TOKEN не найден в .env")
    return Config(bot_token=token, db_url=db_url)