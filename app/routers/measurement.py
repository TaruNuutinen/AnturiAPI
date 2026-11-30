"""
Endpointit

Get data
"""

from fastapi import APIRouter, Depends
from sqlmodel import Session, select
from ..database.database import get_session
from ..database.models import MeasurementIn
from ..database import measurement_crud as crud

router = APIRouter(prefix="/measurement", tags=["measurement"])

# Anturin lähettämä datan tallennus
@router.post("")
def create_measurement(
    measurement: MeasurementIn,
    session: Session = Depends(get_session)
):
    return crud.create_measurement(session, measurement)