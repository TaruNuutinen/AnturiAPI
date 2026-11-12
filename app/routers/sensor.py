"""
Endpointit

Kaikki anturit
    GET /anturit
    - suodatus tilan perusteella
    - `/anturit?Tila=True`
Anturit lohkon perusteella
    GET /anturit/{lohko}
Yksittäinen anturi
    GET /anturi/{id}
    - suodatus mitta-arvot tiettyjen ajankohtien välille
    - `?start=206-11-01T00:00:00&end=206-11-05T23:59:59`
Lisää anturi
    POST /anturi
    {"lohko": "lohko"}
Päivitä anturin tila
    PUT /anturi/{id}
    {"tila": true}
Päivitä anturin lohko
    PUT /anturi/{id}
    {"lohko": "lohko"}
"""
from datetime import datetime

from fastapi import APIRouter, status, Depends
from sqlmodel import Session
from ..database.models import SensorDb, SensorBlockView, SensorIn, SensorSingle
from ..database import sensor_crud as crud
from ..database.database import get_session

router = APIRouter(prefix="/sensor", tags=["sensors"])

# Luotu Modelsit ennen polkuja
@router.get("", response_model=list[SensorDb])
# Luo ekana crud funktiot
def get_all_sensors(*, session: Session = Depends(get_session), status_filter: bool | None = None):
    return crud.get_all_sensors(session, status_filter)

# tietyn lohkon anturit
@router.get("/block/{block}", response_model=list[SensorBlockView])
def get_sensors_by_block(*, session: Session = Depends(get_session), block: str):
    return crud.get_sensors_by_block(session, block)

# yksittäinen anturi
@router.get("/{sensor_id}", response_model=SensorSingle)
def get_sensor_by_id(
    *, 
    session: Session = Depends(get_session), 
    sensor_id: int, 
    start: datetime | None = None,
    end: datetime | None = None
):
    return crud.get_sensor_by_id(
        session,
        sensor_id,
        start,
        end
    )

# Lisää anturi
@router.post(
    "",
    status_code=status.HTTP_201_CREATED,
    response_model=SensorDb
)
def create_sensor(
    *,
    session: Session = Depends(get_session),
    sensor_in: SensorIn
):
    return crud.create_sensor(
        session,
        sensor_in
    )

# Päivitä anturin status
# !!! TARKISTA PITÄÄKÖ TÄNNE OLLA VIRHEPALAUTUKSET
@router.put("/{sensor_id}/status")
def update_sensor_status(
    *,
    session: Session = Depends(get_session),
    sensor_id: int,
    status_value: bool
):
    return crud.update_sensor_status(
        session,
        sensor_id,
        status_value
    )

# Päivitä anturin lohko
@router.put("/{sensor_id}/block")
def update_sensor_block(
    *,
    session: Session = Depends(get_session),
    sensor_id: int,
    block: str
):
    return crud.update_sensor_block(
        session,
        sensor_id,
        block
    )