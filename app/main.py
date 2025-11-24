from fastapi import FastAPI
from .database import engine, Base
from .api import operators, sources, leads

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(operators.router, prefix="/operators", tags=["Operators"])
app.include_router(sources.router, prefix="/sources", tags=["Sources"])
app.include_router(leads.router, prefix="/leads", tags=["Leads"])