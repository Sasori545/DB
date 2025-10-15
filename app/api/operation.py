from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ..database import get_db
from ..crud import operation as crud_operation
from ..schemas import operation as schemas_operation
from ..schemas.operation import OperationsFilter

router = APIRouter(
    prefix="/operations",
    tags=["operations"]  # Групування для документації Swagger/OpenAPI
)

@router.post(
    "/",
    response_model=schemas_operation.Operation,  # Схема, яку повертає API (без пароля)
    status_code=status.HTTP_201_CREATED  # Статус 201 означає "Created"
)

def create_new_operation(operation: schemas_operation.OperationCreate, db: Session = Depends(get_db)):

    return crud_operation.create_operation(db=db, operation=operation)


@router.get('')
def list_operations(filters: OperationsFilter = Depends(), db: Session = Depends(get_db)):
    return crud_operation.find_operations(db=db, filters=filters)

@router.get(
    "/{operation_id}",
    response_model=schemas_operation.Operation
)
def read_single_operation(operation_id: int, db: Session = Depends(get_db)):
    """Отримати інформацію про користувача за ID."""
    db_operation = crud_operation.get_operation(db, operation_id=operation_id)
    if db_operation is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Operation not found"
        )
    return db_operation
