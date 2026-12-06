from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.db import init_db
from app.routers import shipments
from app.config import settings

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Using database:", settings.db_path)
    init_db()
    yield
    
app = FastAPI(title="Shipments API", lifespan=lifespan)
app.include_router(shipments.router) 