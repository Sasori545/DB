# app/crud/user.py

from sqlalchemy.orm import Session
from ..models import user as models
from ..schemas import user as schemas
from typing import Optional


# Тимчасова функція для "хешування" (ЗАМІНЮЄМО НА ПЛЕЙСХОЛДЕР)
def get_password_hash(password: str) -> str:
    """Використовує простий плейсхолдер, щоб уникнути помилок компіляції."""
    return f"placeholder_hash_for_{password}"  # Чистий плейсхолдер


# Функція для верифікації пароля (зараз не потрібна, але залишаємо для повноти)
def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Тимчасова заглушка для верифікації."""
    # У реальному проекті тут має бути логіка порівняння
    return hashed_password == f"placeholder_hash_for_{plain_password}"


# --- CRUD Функції ---

def get_user_by_email(db: Session, email: str) -> Optional[models.User]:
    return db.query(models.User).filter(models.User.email == email).first()


def get_user(db: Session, user_id: int) -> Optional[models.User]:
    return db.query(models.User).filter(models.User.id == user_id).first()


def create_user(db: Session, user: schemas.UserCreate) -> models.User:
    # Хешування пароля
    hashed_password = get_password_hash(user.password)

    db_user = models.User(
        username=user.username,
        email=user.email,
        hashed_password=hashed_password,
        is_active=True
    )

    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    return db_user