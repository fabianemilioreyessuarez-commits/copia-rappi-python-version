from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.dialects.postgresql import UUID
from datetime import datetime
import uuid

from app.core.database import Base

class Usuario(Base):
    __tablename__= "usuarios"

    id= Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    nombre= Column(String(50), nullable=False)
    email= Column(String(100), nullable=False, unique=True)
    telefono= Column(String(20), nullable=False)
    password= Column(String(255), nullable=False)
    creado_en= Column(DateTime, default=datetime.utcnow)