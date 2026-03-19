from pydantic import BaseModel
from typing import List


class CharacterResponse(BaseModel):
    word: str
    pinyin: str
    teacher_tip: str
    sentences: List[str]
    image_url: str
