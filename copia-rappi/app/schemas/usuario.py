from pydantic import BaseModel, EmailStr
from datetime import datetime
from uuid import UUID

class UsuarioBase (BaseModel):
    nombre: str
    email: EmailStr
    telefono: str 
class UsuarioCreate(UsuarioBase):
    password: str

class UsuarioResponse(UsuarioBase):
    id : UUID
    creado_en: datetime

    class Config:
        from_attributes= True

class UsuarioUpdate (BaseModel):
    nombre: str |None = None
    email: EmailStr |None = None
    telefono: str |None = None