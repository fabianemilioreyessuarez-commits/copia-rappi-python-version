from pydantic import BaseModel
from uuid import UUID

class RepartidorBase (BaseModel):
    nombre: str
    vehiculo: str
    telefono: str
    disponible: bool | None = None

class RepartidorCreate(RepartidorBase):
    pass

class RepartidorResponse(RepartidorBase):
    id : UUID

    class Config:
        from_attributes= True

class RepartidorUpdate (BaseModel):
    nombre: str | None = None
    vehiculo: str | None = None
    telefono: str | None = None
    disponible: bool | None = None