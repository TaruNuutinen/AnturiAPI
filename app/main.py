from contextlib import asynccontextmanager
from fastapi import FastAPI
from .routers import measurement, sensor, status
from .database.database import create_db

@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db()
    yield

app = FastAPI(lifespan=lifespan)
app.include_router(sensor.router)
app.include_router(measurement.router)
app.include_router(status.router)