from datetime import datetime

from fastapi import HTTPException
from sqlmodel import Session, select

from .models import (
    SensorDb,
    SensorIn,
    SensorSingle,
    MeasurementDb
)

def get_all_sensors(session: Session):
    return session.exec(select(SensorDb)).all()

"""
FILTER OMINAISUUDELLA
def get_all_sensors(
    session: Session,
    status_filter: bool | None = None
):
    statement = select(SensorDb)

    if status_filter is not None:
        statement = statement.where(
            SensorDb.status == status_filter
        )

    return session.exec(statement).all()
"""

