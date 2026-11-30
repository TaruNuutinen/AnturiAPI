from datetime import datetime, timezone

from sqlmodel import SQLModel, Field, Relationship

# SENSOR

class SensorBase(SQLModel):
    block: str

class SensorIn(SensorBase):
    pass

class SensorDb(SensorBase, table=True):
    id: int = Field(default=None, primary_key=True)

    status: bool = Field(default=True)

    measurements: list["MeasurementDb"] | None = Relationship(
        back_populates="sensor"
    )

    status_changes: list["StatusDb"] | None = Relationship(
        back_populates="sensor"
    )

    latest_temperature: float | None = None
    latest_measurement_time: datetime | None = None

class SensorList(SQLModel):
    id: int
    block: str
    status: bool

class SensorBlockView(SQLModel):
    id: int
    status: bool
    latest_temperature: float | None
    latest_measurement_time: datetime | None


# MEASUREMENT

class MeasurementBase(SQLModel):
    temperature: float # yhden desimaalin tarkkuudella Celsiuksia.

class MeasurementIn(MeasurementBase):
    sensor_id: int
    

class MeasurementDb(MeasurementBase, table=True):
    id: int = Field(default=None, primary_key=True)

    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

    sensor_id: int | None = Field(
        default=None,
        foreign_key="sensordb.id"
    )

    sensor: SensorDb | None = Relationship(
        back_populates="measurements"
    )

class MeasurementSingle(SQLModel):
    id: int
    temperature: float
    timestamp: datetime


# STATUS HISTORY

class StatusBase(SQLModel):
    status: bool

class StatusIn(StatusBase):
    pass

class StatusDb(StatusBase, table=True):
    id: int = Field(default=None, primary_key=True)

    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

    sensor_id: int | None = Field(
        default=None,
        foreign_key="sensordb.id"
    )

    sensor: SensorDb | None = Relationship(
        back_populates="status_changes"
    )

class StatusSingle(SQLModel):
    id: int
    sensor_id: int
    status: bool
    timestamp: datetime


# DETAILED SENSOR VIEW

class SensorSingle(SQLModel):
    id: int
    block: str
    status: bool

    measurements: list[MeasurementSingle] | None