# pydantic модели

from pydantic import BaseModel
from typing import List, Dict

class WordTranslation(BaseModel):
    word: str
    translations: List[str]

class TranslationRequest(BaseModel):
    words: List[str]

class TranslationResponse(BaseModel):
    translations: Dict[str, List[str]]
