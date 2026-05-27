from pydantic import BaseModel, Field
from uuid import UUID

class DetallePedidoBase(BaseModel):
    cantidad: int
    precio_unitario: float

class DetallePedidoCreate(DetallePedidoBase):
    pedido_id: UUID
    producto_id: UUID

class DetallePedidoResponse(DetallePedidoBase):
    id: UUID
    pedido_id: UUID
    producto_id: UUID

    class Config:
        from_attributes = True

class DetallePedidoUpdate(BaseModel):
    cantidad: int | None = None
    precio_unitario: float | None = None