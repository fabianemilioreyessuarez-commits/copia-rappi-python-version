from pydantic import BaseModel
from uuid import UUID

class DireccionBase(BaseModel):
    direccion: str
    ciudad: str
    latitud: float
    longitud: float
    referencia: str

class DireccionCreate(DireccionBase):
    usuario_id: UUID

class DireccionResponse(DireccionBase):
    id: UUID
    usuario_id: UUID

    class Config:
        from_attributes = True

class DireccionUpdate(DireccionBase):
    direccion: str | None = None
    ciudad: str | None = None
    latitud: float | None = None
    longitud: float | None = None
    referencia: str | None = None

