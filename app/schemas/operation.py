from pydantic import BaseModel
from typing import Optional

class OperationCreate(BaseModel):
    name: str
    work_type: str
    technical_conditions: str
    equipment: str
    node: str

class OperationBase(BaseModel):
    name: str
    work_type: str
    technical_conditions: str
    equipment: str
    node: str

class OperationsFilter(BaseModel):
    name: Optional[str] = None
    work_type: Optional[str] = None
    technical_conditions: Optional[str] = None
    equipment: Optional[str] = None
    node: Optional[str] = None

class Operation(OperationBase):
    id: int

    class Config:
        from_attributes = True
