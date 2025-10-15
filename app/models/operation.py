from sqlalchemy import Column, Integer, String

from ..database import Base

class Operation(Base):
    __tablename__ = "operations"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String,  index=True)
    work_type = Column(String,  index=True)
    technical_conditions = Column(String,  index=True)
    equipment = Column(String,  index=True)
    node = Column(String,  index=True)
