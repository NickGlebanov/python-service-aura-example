import httpx
from app.config import config

async def fetch_translation(word: str) -> list[str]:
    params = {
        "key": config.yandex_api.api_key,
        "lang": config.yandex_api.lang,
        "text": word
    }
    async with httpx.AsyncClient() as client:
        resp = await client.get(config.yandex_api.url, params=params)
        resp.raise_for_status()
        data = resp.json()

    translations = []
    for definition in data.get('def', []):
        for tr in definition.get('tr', []):
            translations.append(tr['text'])
    return translations or ["Перевод не найден"]
