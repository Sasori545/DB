# app/database.py

from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os
from dotenv import load_dotenv

# Завантажуємо змінні середовища з .env
load_dotenv()

# Отримання URL бази даних з оточення
DATABASE_URL = os.getenv("DATABASE_URL")

# Створення рушія (engine) для підключення до БД
# 'connect_args={"check_same_thread": False}' потрібен лише для SQLite, але залишаємо для прикладу
engine = create_engine(
    DATABASE_URL
)

# Створення сесії для взаємодії з БД
SessionLocal = sessionmaker(autoflush=True, bind=engine)

# Базовий клас для створення моделей SQLAlchemy
Base = declarative_base()

# Dependency (залежність) для отримання сесії БД у роутах FastAPI
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()