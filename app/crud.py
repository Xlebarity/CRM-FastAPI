from sqlalchemy.orm import Session
from sqlalchemy import and_
from typing import List, Optional
from . import models, schemas

# --- Operator ---
def get_operator(db: Session, operator_id: int) -> Optional[models.Operator]:
    return db.query(models.Operator).filter(models.Operator.id == operator_id).first()

def get_operators(db: Session, skip: int = 0, limit: int = 100) -> List[models.Operator]:
    return db.query(models.Operator).offset(skip).limit(limit).all()

def create_operator(db: Session, operator: schemas.OperatorCreate) -> models.Operator:
    db_operator = models.Operator(name=operator.name, active=operator.active, max_load=operator.max_load)
    db.add(db_operator)
    db.commit()
    db.refresh(db_operator)
    return db_operator

def update_operator(db: Session, operator_id: int, operator_update: schemas.OperatorUpdate) -> Optional[models.Operator]:
    db_operator = get_operator(db, operator_id)
    if not db_operator:
        return None
    if operator_update.active is not None:
        db_operator.active = operator_update.active
    if operator_update.max_load is not None:
        db_operator.max_load = operator_update.max_load
    db.commit()
    db.refresh(db_operator)
    return db_operator

# --- Lead ---
def get_lead_by_external_id(db: Session, external_id: str) -> Optional[models.Lead]:
    return db.query(models.Lead).filter(models.Lead.external_id == external_id).first()

def create_lead(db: Session, lead: schemas.LeadCreate) -> models.Lead:
    db_lead = models.Lead(external_id=lead.external_id)
    db.add(db_lead)
    db.commit()
    db.refresh(db_lead)
    return db_lead

def get_leads(db: Session, skip: int = 0, limit: int = 100) -> List[models.Lead]:
    return db.query(models.Lead).offset(skip).limit(limit).all()

# --- Source ---
def get_source(db: Session, source_id: int) -> Optional[models.Source]:
    return db.query(models.Source).filter(models.Source.id == source_id).first()

def get_sources(db: Session, skip: int = 0, limit: int = 100) -> List[models.Source]:
    return db.query(models.Source).offset(skip).limit(limit).all()

def create_source(db: Session, source: schemas.SourceCreate) -> models.Source:
    db_source = models.Source(name=source.name)
    db.add(db_source)
    db.commit()
    db.refresh(db_source)
    return db_source

def update_source_weights(db: Session, source_id: int, weights: List[schemas.WeightEntry]) -> Optional[models.Source]:
    source = get_source(db, source_id)
    if not source:
        return None

    # Очистить текущие веса
    db.execute(
        models.operator_source.delete().where(models.operator_source.c.source_id == source_id)
    )
    # Добавить новые веса
    for w in weights:
        db.execute(models.operator_source.insert().values(
            operator_id=w.operator_id,
            source_id=source_id,
            weight=w.weight
        ))
    db.commit()
    db.refresh(source)
    return source