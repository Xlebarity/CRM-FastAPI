from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from .. import schemas, crud
from ..database import SessionLocal

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=schemas.SourceInDB)
def create_source(source: schemas.SourceCreate, db: Session = Depends(get_db)):
    db_source = crud.create_source(db, source)
    return db_source

@router.get("/", response_model=List[schemas.SourceInDB])
def read_sources(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    sources = crud.get_sources(db, skip=skip, limit=limit)
    return sources

@router.put("/{source_id}/weights", response_model=schemas.SourceInDB)
def update_weights(source_id: int, update: schemas.SourceUpdateWeights, db: Session = Depends(get_db)):
    source = crud.update_source_weights(db, source_id, update.weights)
    if not source:
        raise HTTPException(status_code=404, detail="Source not found")
    return source