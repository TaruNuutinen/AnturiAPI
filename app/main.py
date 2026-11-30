from contextlib import asynccontextmanager
from fastapi import FastAPI
from .routers import sensor, status, measurement
from .database.database import create_db

from fastapi.middleware.cors import CORSMiddleware

@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db()
    yield

app = FastAPI(lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_headers=["*"],
    allow_methods=["*"]
)

app.include_router(sensor.router)
app.include_router(measurement.router)
app.include_router(status.router)