from fastapi import HTTPException, status, Response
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
            detail=f"Sensoria ei löytynyt", 
            status_code=status.HTTP_404_NOT_FOUND
        )

    db_measurement = MeasurementDb(
        sensor_id=measurement.sensor_id,
        temperature=measurement.temperature,
    )

    session.add(db_measurement)

    # Päivitä anturin viimeisin mittaus
    sensor.latest_temperature = measurement.temperature
    sensor.latest_measurement_time = db_measurement.timestamp

    session.add(sensor)    
    session.commit()
    session.refresh(db_measurement)

    return db_measurement


# Poista mittaustulos id:n perusteella

def delete_measurement_by_id(session: Session, id: int):
    measurement = session.get(MeasurementDb, id)
    if not measurement:
        raise HTTPException(
            detail=f"Mittaustulosta id:llä {id} ei löytynyt", 
            status_code=status.HTTP_404_NOT_FOUND
        )

    session.delete(measurement)
    session.commit()

    return Response(status_code=status.HTTP_204_NO_CONTENT)