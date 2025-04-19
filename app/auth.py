from fastapi import HTTPException, Header
from app.config import config

async def verify_api_key(x_api_key: str = Header(...)):
    if x_api_key not in config.auth.api_keys:
        raise HTTPException(status_code=401, detail="Unauthorized")
