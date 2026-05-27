from sqlalchemy import Column, String, Numeric
from sqlalchemy.dialects.postgresql import UUID
import uuid

from app.core.database import Base

class Comercio(Base):
    __tablename__="comercios"
    id= Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    nombre = Column (String)
    tipo = Column(String)
    direccion = Column(String)
    ciudad = Column(String)
    latitud = Column(Numeric)
    longitud = Column(Numeric)
    calificacion = Column(Numeric, default=0)