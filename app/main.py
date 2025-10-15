
# app/main.py (Змінені імпорти)

from fastapi import FastAPI
from . import models # Для models.Base.metadata.create_all
from .database import engine

# --- КОМПОНЕНТИ API (Роутери) ---
# Імпортуємо роутер для Items (з app/api/item.py)
from .api import item as item_api
# Імпортуємо роутер для Users (з app/api/user.py)
from .api import user as user_api
from .api import operation as operation_api

# --- КОМПОНЕНТИ МОДЕЛЕЙ (Для create_all) ---
# Імпортуємо моделі, щоб SQLAlchemy їх "побачив"
from .models import item
from .models import user
from .models import operation

# Створення таблиць
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="FastAPI PostgreSQL Modular API")

# Включення роутерів: використовуємо об'єкти з імпортованих файлів API
app.include_router(item_api.router) # <--- ПОТРІБНО ВИКОРИСТОВУВАТИ item_api.router
app.include_router(user_api.router)
app.include_router(operation_api.router)


@app.get("/")
def read_root():
    return {"message": "Welcome to the Modular FastAPI API"}