# app/api/item.py

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from ..crud import item as crud # Імпортуємо CRUD-функції
from ..schemas import item as schemas # Імпортуємо схеми

# Створюємо роутер, який буде включений у main.py
router = APIRouter(
    prefix="/items",
    tags=["items"] # Групування для документації Swagger
)

@router.post("/", response_model=schemas.Item)
def create_new_item(item: schemas.ItemCreate, db: Session = Depends(get_db)):
    """Створити новий елемент у списку."""
    return crud.create_item(db, item=item)

@router.get("/", response_model=list[schemas.Item])
def read_all_items(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    """Отримати список усіх елементів."""
    items = crud.get_items(db, skip=skip, limit=limit)
    return items

@router.get("/{item_id}", response_model=schemas.Item)
def read_single_item(item_id: int, db: Session = Depends(get_db)):
    """Отримати один елемент за ID."""
    db_item = crud.get_item(db, item_id=item_id)
    if db_item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    return db_item