from fastapi import HTTPException
from sqlmodel import Session
from .models import (
    MeasurementIn,
    MeasurementDb,
    SensorDb
)

# simulaattorin lähettämän datan tallennus
def create_measurement(
    session: Session,
    measurement: MeasurementIn,
):

    sensor = session.get(SensorDb, measurement.sensor_id)

    if sensor is None:
        raise HTTPException(
            status_code=404,
            detail="Sensor not found"
        )

    db_measurement = MeasurementDb(
        sensor_id=measurement.sensor_id,
        temperature=measurement.temperature,
    )

    session.add(db_measurement)
    session.commit()
    session.refresh(db_measurement)

    return db_measurement