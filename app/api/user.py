# app/api/user.py

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ..database import get_db
from ..crud import user as crud_user  # Імпортуємо CRUD-функції для User
from ..schemas import user as schemas_user  # Імпортуємо схеми для User

# Створюємо роутер
router = APIRouter(
    prefix="/users",
    tags=["users"]  # Групування для документації Swagger/OpenAPI
)


@router.post(
    "/",
    response_model=schemas_user.User,  # Схема, яку повертає API (без пароля)
    status_code=status.HTTP_201_CREATED  # Статус 201 означає "Created"
)
def create_new_user(user: schemas_user.UserCreate, db: Session = Depends(get_db)):
    """
    Створити нового користувача.
    Перевіряє, чи не існує користувач з такою ж поштою.
    """
    # 1. Перевірка на існування користувача з такою поштою
    db_user = crud_user.get_user_by_email(db, email=user.email)
    if db_user:
        # Якщо користувач знайдений, повертаємо помилку 400 (Bad Request)
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )

    # 2. Якщо користувач унікальний, створюємо його за допомогою CRUD-функції
    return crud_user.create_user(db=db, user=user)


@router.get(
    "/{user_id}",
    response_model=schemas_user.User
)
def read_single_user(user_id: int, db: Session = Depends(get_db)):
    """Отримати інформацію про користувача за ID."""
    db_user = crud_user.get_user(db, user_id=user_id)
    if db_user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    return db_user