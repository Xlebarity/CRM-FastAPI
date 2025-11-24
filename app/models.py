from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, Table, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from .database import Base

# Связующая таблица Operator-Source с весом
operator_source = Table(
    'operator_source',
    Base.metadata,
    Column('operator_id', Integer, ForeignKey('operators.id')),
    Column('source_id', Integer, ForeignKey('sources.id')),
    Column('weight', Integer, nullable=False, default=0)
)

class Operator(Base):
    __tablename__ = "operators"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True)
    active = Column(Boolean, default=True)
    max_load = Column(Integer, default=5)  # лимит активных лидов
    contacts = relationship("Contact", back_populates="operator")
    sources = relationship("Source", secondary=operator_source, back_populates="operators")

class Lead(Base):
    __tablename__ = "leads"
    id = Column(Integer, primary_key=True, index=True)
    external_id = Column(String, unique=True, index=True)  # уникальный для определения лида
    contacts = relationship("Contact", back_populates="lead")

class Source(Base):
    __tablename__ = "sources"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True)
    operators = relationship("Operator", secondary=operator_source, back_populates="sources")
    contacts = relationship("Contact", back_populates="source")

class Contact(Base):
    __tablename__ = "contacts"
    id = Column(Integer, primary_key=True, index=True)
    lead_id = Column(Integer, ForeignKey("leads.id"))
    source_id = Column(Integer, ForeignKey("sources.id"))
    operator_id = Column(Integer, ForeignKey("operators.id"), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    lead = relationship("Lead", back_populates="contacts")
    source = relationship("Source", back_populates="contacts")
    operator = relationship("Operator", back_populates="contacts")