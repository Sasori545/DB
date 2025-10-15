# app/schemas/user.py

from pydantic import BaseModel, EmailStr


# 1. Схема для створення нового користувача (вхідні дані)
class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str


# 2. Базова схема користувача (загальні поля)
class UserBase(BaseModel):
    username: str
    email: EmailStr
    is_active: bool


# 3. Схема, що використовується для повернення даних користувача (вихідні дані)
class User(UserBase):
    id: int

    class Config:
        from_attributes = True