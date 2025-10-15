from sqlalchemy.orm import Session

from ..models.operation import Operation
from ..schemas.operation import OperationCreate, OperationsFilter
from typing import Optional

def find_operations(db:Session, filters: OperationsFilter) -> list[type[Operation]]:
    query = db.query(Operation)

    if filters.name:
        query = query.filter(Operation.name.ilike(f"%{filters.name}%"))
    if filters.work_type:
        query = query.filter(Operation.work_type == filters.work_type)
    if filters.technical_conditions:
        query = query.filter(Operation.technical_conditions.ilike(f"%{filters.technical_conditions}%"))
    if filters.equipment:
        query = query.filter(Operation.equipment.ilike(f"%{filters.equipment}%"))
    if filters.node:
        query = query.filter(Operation.node.ilike(f"%{filters.node}%"))

    return query.all()

def get_operation(db: Session, operation_id: int) -> Optional[Operation]:
    return db.query(Operation).filter(Operation.id == operation_id).first()

def create_operation(db: Session, operation: OperationCreate) -> Operation:
    db_operation = Operation(
        name=operation.name,
        work_type=operation.work_type,
        technical_conditions=operation.technical_conditions,
        equipment=operation.equipment,
        node=operation.node,
    )

    db.add(db_operation)
    db.commit()
    db.refresh(db_operation)

    return db_operation
