# app/models/user.py

from sqlalchemy import Boolean, Column, Integer, String
from sqlalchemy.orm import relationship

from ..database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String, nullable=False) # Поле для хешованого пароля
    is_active = Column(Boolean, default=True)

    # Приклад зв'язку з іншою таблицею (якщо вона є, наприклад 'items')
    # items = relationship("Item", back_populates="owner")