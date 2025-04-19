from pydantic import BaseModel
import yaml
from pathlib import Path

class RedisConfig(BaseModel):
    host: str
    port: int
    db: int

class YandexAPIConfig(BaseModel):
    url: str
    api_key: str
    lang: str

class AuthConfig(BaseModel):
    api_keys: list[str]

class Config(BaseModel):
    redis: RedisConfig
    yandex_api: YandexAPIConfig
    auth: AuthConfig

def load_config(path: str = "config.yaml") -> Config:
    with Path(path).open() as f:
        data = yaml.safe_load(f)
    return Config(**data)

config = load_config()
