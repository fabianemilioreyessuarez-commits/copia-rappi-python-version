from pydantic import BaseModel
from uuid import UUID

class ComercioBase(BaseModel):
    nombre: str
    tipo: str
    direccion: str
    ciudad: str
    latitud: float
    longitud: float
    calificacion: float | None = 0.0

class ComercioCreate(ComercioBase):
    pass

class ComercioResponse(ComercioBase):
    id: UUID

    class Config:
        from_attributes = True

class ComercioUpdate(BaseModel):
    nombre: str | None = None
    tipo: str | None = None
    direccion: str | None = None
    ciudad: str | None = None
    latitud: float | None = None
    longitud: float | None = None
    calificacion: float | None = 0.0