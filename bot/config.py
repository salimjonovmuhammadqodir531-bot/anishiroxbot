"""
Bot konfiguratsiyasi — muhit o'zgaruvchilaridan (environment variables)
sozlamalarni o'qiydi.
"""
import os
from dataclasses import dataclass, field


def _parse_channels(raw: str | None) -> list[str]:
    if not raw:
        return []
    result = []
    for item in raw.split(","):
        item = item.strip()
        if not item:
            continue
        if not item.startswith("@") and not item.startswith("-100"):
            item = f"@{item}"
        result.append(item)
    return result


def _normalize_db_url(url: str) -> str:
    if url.startswith("postgres://"):
        url = url.replace("postgres://", "postgresql+asyncpg://", 1)
    elif url.startswith("postgresql://") and "+asyncpg" not in url:
        url = url.replace("postgresql://", "postgresql+asyncpg://", 1)
    return url


@dataclass
class Config:
    bot_token: str
    admin_ids: list[int]
    database_url: str
    redis_url: str
    required_channels: list[str] = field(default_factory=list)
    support_contact: str = "@admin"


def load_config() -> Config:
    bot_token = os.getenv("BOT_TOKEN")
    if not bot_token:
        raise RuntimeError("BOT_TOKEN topilmadi! .env faylida yoki Render Environment Variables'da BOT_TOKEN'ni kiriting.")

    admin_ids_raw = os.getenv("ADMIN_IDS", "")
    admin_ids = [int(x.strip()) for x in admin_ids_raw.split(",") if x.strip().isdigit()]

    database_url = _normalize_db_url(os.getenv("DATABASE_URL", "sqlite+aiosqlite:///bot.db"))
    redis_url = os.getenv("REDIS_URL", "redis://localhost:6379/0")
    required_channels = _parse_channels(os.getenv("REQUIRED_CHANNELS"))
    support_contact = os.getenv("SUPPORT_CONTACT", "@admin")

    return Config(
        bot_token=bot_token,
        admin_ids=admin_ids,
        database_url=database_url,
        redis_url=redis_url,
        required_channels=required_channels,
        support_contact=support_contact,
    )


config = load_config()
