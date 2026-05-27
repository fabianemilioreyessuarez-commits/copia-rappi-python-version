from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
import uuid

from app.core.database import Base

class Direccion(Base):
    __tablename__= "direcciones"

    id= Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    usuario_id = Column(UUID(as_uuid=True), ForeignKey("usuarios.id"), nullable=False)
    direccion= Column(String(200), nullable=False)
    ciudad= Column(String(50), nullable=False)
    latitud= Column(String(20), nullable=False)
    longitud= Column(String(20), nullable=False)
    referencia= Column(String(200), nullable=True)
    