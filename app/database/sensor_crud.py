from datetime import datetime

from fastapi import HTTPException, status
from sqlmodel import Session, select
from ..database.status_crud import create_status_change

from .models import (
    SensorDb,
    SensorIn,
    MeasurementDb
)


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


def get_sensors_by_block(
    session: Session,
    block: str
):
    statement = select(SensorDb).where(
        SensorDb.block == block
    )

    sensors = session.exec(statement).all()

    if not sensors:
        raise HTTPException(
            status_code=404,
            detail=f"Lohkoa {block} ei löydy", status_code=status.HTTP_404_NOT_FOUND
        )

    return sensors


def get_sensor_by_id(
    session: Session,
    sensor_id: int,
    start: datetime | None = None,
    end: datetime | None = None
):
    sensor = session.get(
        SensorDb,
        sensor_id
    )

    if not sensor:
        raise HTTPException(
            status_code=404,
            detail=f"Anturia id:llä {sensor_id} ei löydy", status_code=status.HTTP_404_NOT_FOUND
        )

    measurement_query = select(MeasurementDb).where(
        MeasurementDb.sensor_id == sensor_id
    )

    if start:
        measurement_query = measurement_query.where(
            MeasurementDb.timestamp >= start
        )

    if end:
        measurement_query = measurement_query.where(
            MeasurementDb.timestamp <= end
        )

    if start is None and end is None:
        measurement_query = (
            measurement_query
            .order_by(MeasurementDb.timestamp.desc())
            .limit(10)
        )
    else:
        measurement_query = (
            measurement_query
            .order_by(MeasurementDb.timestamp.desc())
        )

    measurements = session.exec(
        measurement_query
    ).all()

    return {
        "id": sensor.id,
        "block": sensor.block,
        "status": sensor.status,
        "measurements": measurements
    }


def create_sensor(
    session: Session,
    sensor_in: SensorIn
):
    sensor = SensorDb.model_validate(
        sensor_in
    )

    session.add(sensor)
    session.commit()
    session.refresh(sensor)

    return sensor


def update_sensor_status(
    session: Session,
    sensor_id: int,
    new_status: bool
):
    sensor = session.get(
        SensorDb,
        sensor_id
    )

    if not sensor:
        raise HTTPException(
            status_code=404,
            detail=f"Anturia id:llä {sensor_id} ei löydy", status_code=status.HTTP_404_NOT_FOUND
        )

    if sensor.status != new_status:
        sensor.status = new_status

        create_status_change(
            session,
            sensor_id=sensor.id,
            status=new_status
        )

    session.add(sensor)
    session.commit()
    session.refresh(sensor)

    return sensor


def update_sensor_block(
    session: Session,
    sensor_id: int,
    block: str
):
    sensor = session.get(
        SensorDb,
        sensor_id
    )

    if not sensor:
        raise HTTPException(
            status_code=404,
            detail="Anturia id:llä {sensor_id} ei löydy", status_code=status.HTTP_404_NOT_FOUND
        )

    sensor.block = block

    session.add(sensor)
    session.commit()
    session.refresh(sensor)

    return sensor