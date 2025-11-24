from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional

from .. import models, schemas, crud
from ..database import SessionLocal

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/contact", response_model=schemas.ContactInDB)
def create_contact(contact: schemas.ContactCreate, db: Session = Depends(get_db)):
    # 1. Найти или создать лида
    lead = crud.get_lead_by_external_id(db, contact.lead_external_id)
    if not lead:
        lead = crud.create_lead(db, schemas.LeadCreate(external_id=contact.lead_external_id))

    # 2. Найти источник
    source = crud.get_source(db, contact.source_id)
    if not source:
        raise HTTPException(status_code=404, detail="Source not found")

    # 3. Получить операторов источника с активностью и не превышающими лимит
    # Нужно реализовать логику выбор оператора по весам (следующий шаг)

    # Заготовка: пока оператор не назначается
    contact_db = models.Contact(
        lead_id=lead.id,
        source_id=source.id,
        operator_id=None
    )
    db.add(contact_db)
    db.commit()
    db.refresh(contact_db)

    return contact_db