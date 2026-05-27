from pydantic import BaseModel, Field
from uuid import UUID
from datetime import datetime

class PedidoBase(BaseModel):
    estado: str | None= None
    total: float | None= None

class PedidoCreate(PedidoBase):
    usuario_id: UUID
    direccion_id: UUID
    repartidor_id: UUID

class PedidoResponse(PedidoBase):
    id: UUID
    usuario_id: UUID
    direccion_id: UUID
    repartidor_id: UUID | None = None
    creado_en: datetime

    class Config:
        from_attributes = True

class PedidoUpdate(BaseModel):
    estado: str | None = None
    total: float | None = None
    repartidor_id: UUID | None = None 