from pydantic import BaseModel, Field
from uuid import UUID
from datetime import datetime

class PagoBase(BaseModel):
    metodo: str | None= None
    estado: str | None= None
    monto: float | None= None

class PagoCreate(PagoBase):
    pedido_id: UUID

class PagoResponse(PagoBase):
    id: UUID
    pedido_id: UUID
    fecha: datetime

    class Config:
        from_attributes = True

class PagoUpdate(BaseModel):
    metodo: str | None = None
    estado: str | None = None
    monto: float | None = None