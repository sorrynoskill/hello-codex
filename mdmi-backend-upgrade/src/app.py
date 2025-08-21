from fastapi import FastAPI
from .routers import system, strategy
from .db import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI(title="MDMI API")

app.include_router(system.router)
app.include_router(strategy.router)
