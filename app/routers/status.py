"""
### Yksittäisen anturin tilamuutokset

- GET `/tila/{id}`
- Palauttaa listan kaikista anturin tilamuutoksista ajankohtineen
- jos id:tä ei löydy palauttaa 404 ("id:tä ei löydy")

"""
from fastapi import APIRouter, Depends
from sqlmodel import Session
from ..database.models import StatusSingle, SensorDb
from ..database import status_crud as crud
from ..database.database import get_session

router = APIRouter(prefix="/status", tags=["status"])

# Hae yksittäisen anturin tilamuutokset
@router.get("/{sensor_id}", response_model=list[StatusSingle])
def get_status_history(*, session: Session = Depends(get_session), sensor_id: int):
    return crud.get_status_history(session, sensor_id)

# Hae anturit tilan mukaan
@router.get("", response_model=list[SensorDb])
def get_sensors_by_status(*, session: Session = Depends(get_session), status: bool):
    return crud.get_sensors_by_status(session, status)