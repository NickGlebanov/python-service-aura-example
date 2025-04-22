from fastapi import FastAPI, Depends, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from app.models import TranslationRequest, TranslationResponse
from app.redis_client import get_translation, save_translation
from app.api_client import fetch_translation
from app.auth import verify_api_key
import logging

app = FastAPI(title="Translation Microservice")
log = logging.getLogger("uvicorn.error")

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    log.error(
        "422 ValidationError on %s %s\nerrors=%s\nbody=%s",
        request.method,
        request.url.path,
        exc.errors(),          # список ошибок pydantic
        exc.body               # исходный JSON / form‑данные
    )
    # можно вернуть стандартный ответ FastAPI,
    # а можно «косметически» изменить под себя:
    return JSONResponse(status_code=422, content={"detail": exc.errors()})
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
