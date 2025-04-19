from fastapi import FastAPI, Depends
from app.models import TranslationRequest, TranslationResponse
from app.redis_client import get_translation, save_translation
from app.api_client import fetch_translation
from app.auth import verify_api_key

app = FastAPI(title="Translation Microservice")

@app.post("/translate", response_model=TranslationResponse)
async def translate(request: TranslationRequest, _: None = Depends(verify_api_key)):
    result = {}
    for word in request.words:
        translations = await get_translation(word)
        if translations:
            result[word] = translations
        else:
            translations = await fetch_translation(word)
            result[word] = translations
            await save_translation(word, translations)
    return TranslationResponse(translations=result)
