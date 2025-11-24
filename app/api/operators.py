from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from .. import schemas, crud, models
from ..database import SessionLocal

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=schemas.OperatorInDB)
def create_operator(operator: schemas.OperatorCreate, db: Session = Depends(get_db)):
    db_operator = crud.create_operator(db, operator)
    return db_operator

@router.get("/", response_model=List[schemas.OperatorInDB])
def read_operators(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    operators = crud.get_operators(db, skip=skip, limit=limit)
    return operators

@router.patch("/{operator_id}", response_model=schemas.OperatorInDB)
def update_operator(operator_id: int, operator_update: schemas.OperatorUpdate, db: Session = Depends(get_db)):
    db_operator = crud.update_operator(db, operator_id, operator_update)
    if not db_operator:
        raise HTTPException(status_code=404, detail="Operator not found")
    return db_operator