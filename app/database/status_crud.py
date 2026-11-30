"""
### Yksittäisen anturin tilamuutokset

- GET `/tila/{id}`
- Palauttaa listan kaikista anturin tilamuutoksista ajankohtineen
- jos id:tä ei löydy palauttaa 404 ("id:tä ei löydy")


Funktio kirjaa tauluun, kun tila muuttuu.

class StatusDb(StatusBase, table=True):
    id: int = Field(default=None, primary_key=True)

    timestamp: datetime = Field(default_factory=datetime.now)

    sensor_id: int | None = Field(
        default=None,
        foreign_key="sensordb.id"
    )

    sensor: SensorDb | None = Relationship(
        back_populates="status_changes"
    )


class StatusSingle(SQLModel):
    id: int
    status: bool
    timestamp: datetime

"""

from datetime import datetime, timezone

from fastapi import HTTPException
from sqlmodel import Session, select

from .models import (
    StatusDb,
    SensorDb
)

def get_sensors_by_status(
        session: Session,
        status: bool
):
    statement = select(SensorDb).where(
            SensorDb.status == status
        )

    sensors = session.exec(statement).all()

    if not sensors:
            raise HTTPException(
                status_code=404,
                detail=f"Yhtään sensoria ei ole valitsemassasi tilassa."
            )

    return sensors

def get_status_history(
    session: Session,
    sensor_id: int
):
    statement = (
        select(StatusDb)
        .where(StatusDb.sensor_id == sensor_id)
        .order_by(StatusDb.timestamp)
    )

    status_changes = session.exec(statement).all()

    if not status_changes:
        raise HTTPException(
            status_code=404,
            detail=f"Sensorille {sensor_id} ei löytynyt tilamuutoksia"
        )

    return status_changes

# Funktiota käytetään sensor_crud.py def update_sensor_status funktiossa
def create_status_change(
    session: Session,
    sensor_id: int,
    status: bool
):
    status_change = StatusDb(
        sensor_id=sensor_id,
        status=status
    )

    session.add(status_change)

# Funktio graafi
def get_graph(
    session: Session,
    start_time: datetime,
    end_time: datetime
):

    # Lisätään UTC-aikavyöhyke, jos sitä ei ole
    if start_time.tzinfo is None:
        start_time = start_time.replace(tzinfo=timezone.utc)

    if end_time.tzinfo is None:
        end_time = end_time.replace(tzinfo=timezone.utc)
    
    statement = (
        select(StatusDb)
        .where(StatusDb.timestamp >= start_time)
        .where(StatusDb.timestamp <= end_time)
        .order_by(StatusDb.timestamp)
    )

    events = session.exec(statement).all()

    if not events:
            raise HTTPException(
                status_code=404,
                detail=f"Valitulle ajankohdalle {start_time} - {end_time} ei löytynyt tilamuutoksia"
            )

    return events