from pydantic import BaseModel, Field
from uuid import UUID

class ProductoBase(BaseModel):
    nombre: str
    descripcion: str
    precio: float
    disponible: bool | None = None

class ProductoCreate(ProductoBase):
    comercio_id: UUID = Field(description="ID del comercio al que pertenece el producto")

class ProductoResponse(ProductoBase):
    id: UUID
    comercio_id: UUID

    class Config:
        from_attributes = True

class ProductoUpdate(BaseModel):
    nombre: str | None= None
    descripcion: str | None= None
    precio: float | None= None
    disponible: bool | None = None