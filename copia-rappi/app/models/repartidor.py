from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
import uuid

from app.core.database import Base

class Repartidor(Base):
    __tablename__= "repartidores"

    id= Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    nombre= Column(String(50), nullable=False)
    telefono= Column(String(30), nullable=False)
    vehiculo= Column(String(20), nullable=False)
    disponible= Column(Boolean, default=True)