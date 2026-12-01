"""
### Yksittäisen anturin tilamuutokset

- GET `/tila/{id}`
- Palauttaa listan kaikista anturin tilamuutoksista ajankohtineen
- jos id:tä ei löydy palauttaa 404 ("id:tä ei löydy")

"""
from datetime import datetime
from fastapi import APIRouter, Depends
from sqlmodel import Session
from ..database.models import StatusSingle, SensorList, StatusDb
from ..database import status_crud as crud
from ..database.database import get_session

router = APIRouter(prefix="/status", tags=["status"])

# Graafi tilanmuutoksista
@router.get("/graph", response_model=list[StatusDb])
def get_graph(*, session: Session = Depends(get_session), start_time: datetime, end_time: datetime):
    return crud.get_graph(session, start_time, end_time)

# Hae yksittäisen anturin tilamuutokset
@router.get("/{sensor_id}", response_model=list[StatusSingle])
def get_status_history(*, session: Session = Depends(get_session), sensor_id: int):
    return crud.get_status_history(session, sensor_id)

# Hae anturit tilan mukaan
@router.get("", response_model=list[SensorList])
def get_sensors_by_status(*, session: Session = Depends(get_session), status: bool):
    return crud.get_sensors_by_status(session, status)

