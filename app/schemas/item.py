# app/schemas/item.py

from pydantic import BaseModel

# Схема для створення нового об'єкта
class ItemCreate(BaseModel):
    title: str
    description: str | None = None

# Схема для відповіді API
class Item(ItemCreate):
    id: int
    is_done: bool

    class Config:
        from_attributes = True