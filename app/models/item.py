# app/models/item.py

from sqlalchemy import Column, Integer, String, Boolean
from ..database import Base # Зверніть увагу на змінене імпортування Base

class Item(Base):
    """Модель SQLAlchemy для таблиці 'items'."""
    __tablename__ = "items"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    description = Column(String, index=True)
    is_done = Column(Boolean, default=False)