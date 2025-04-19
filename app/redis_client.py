import redis.asyncio as redis
from app.config import config

redis_client = redis.Redis(
    host=config.redis.host,
    port=config.redis.port,
    db=config.redis.db,
    decode_responses=True
)

async def get_translation(word: str) -> list[str] | None:
    data = await redis_client.get(word)
    return data.split("|") if data else None

async def save_translation(word: str, translations: list[str]):
    await redis_client.set(word, "|".join(translations))
