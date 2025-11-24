from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime

class OperatorBase(BaseModel):
    name: str = Field(..., example="Иван Иванов")
    active: Optional[bool] = True
    max_load: Optional[int] = 5

class OperatorCreate(OperatorBase):
    pass

class OperatorUpdate(BaseModel):
    active: Optional[bool]
    max_load: Optional[int]

class OperatorInDB(OperatorBase):
    id: int

    class Config:
        orm_mode = True

class LeadBase(BaseModel):
    external_id: str = Field(..., example="user123")

class LeadCreate(LeadBase):
    pass

class LeadInDB(LeadBase):
    id: int

    class Config:
        orm_mode = True

class SourceBase(BaseModel):
    name: str = Field(..., example="TelegramBotA")

class SourceCreate(SourceBase):
    pass

class WeightEntry(BaseModel):
    operator_id: int
    weight: int = Field(..., ge=0, example=10)

class SourceUpdateWeights(BaseModel):
    weights: List[WeightEntry] = []

class SourceInDB(SourceBase):
    id: int

    class Config:
        orm_mode = True

class ContactBase(BaseModel):
    lead_external_id: str
    source_id: int

class ContactCreate(ContactBase):
    extra_data: Optional[dict] = None  # любые дополнительные данные обращения

class ContactInDB(BaseModel):
    id: int
    lead_id: int
    source_id: int
    operator_id: Optional[int] = None
    created_at: datetime

    class Config:
        orm_mode = True