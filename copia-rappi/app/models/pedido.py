from sqlalchemy import Column, Integer, String, ForeignKey, Numeric, DateTime
from sqlalchemy.dialects.postgresql import UUID
from datetime import datetime
import uuid

from app.core.database import Base

class Pedido(Base):
    __tablename__= "pedidos"

    id= Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    usuario_id= Column(UUID(as_uuid=True), ForeignKey("usuarios.id"), nullable=False)
    repartidor_id= Column(UUID(as_uuid=True), ForeignKey("repartidores.id"), nullable=False)
    direccion_id= Column(UUID(as_uuid=True), ForeignKey("direcciones.id"), nullable=False)
    estado= Column(String(20), nullable=False, default="pendiente")
    total= Column(Numeric, nullable=False)
    creado_en= Column(DateTime, default=datetime.utcnow)