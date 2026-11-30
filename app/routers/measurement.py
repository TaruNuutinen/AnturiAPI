"""
Endpointit

Get data
"""

from fastapi import APIRouter, Depends
from sqlmodel import Session

from ..database.database import get_session
from ..database.models import MeasurementIn, MeasurementSingle
from ..database import measurement_crud as crud

router = APIRouter(prefix="/measurement", tags=["measurement"])

# Anturin lähettämä datan tallennus
@router.post("", response_model=MeasurementSingle)
def create_measurement(
    *,
    session: Session = Depends(get_session),
    measurement: MeasurementIn,
):
    return crud.create_measurement(session, measurement)