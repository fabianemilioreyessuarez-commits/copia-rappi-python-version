from sqlalchemy import Column, Integer, String, Numeric, Boolean, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
import uuid

from app.core.database import Base

class Producto(Base):
    __tablename__= "productos"

    id= Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    comercio_id= Column(UUID(as_uuid=True), ForeignKey("comercios.id"), nullable=False)
    nombre = Column(String, nullable=False)
    descripcion = Column(String)
    precio = Column(Numeric, nullable=False)
    disponible = Column(Boolean, default=True)