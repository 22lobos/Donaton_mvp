from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from database import Base


class Necesidad(Base):
    __tablename__ = "necesidades"

    id = Column(Integer, primary_key=True, index=True)
    comuna = Column(String, index=True)
    tipo_item = Column(String, index=True)
    cantidad = Column(Integer)
    urgencia = Column(String)  # "alta", "media", "baja"
    estado = Column(String, default="pendiente")  # "pendiente" o "resuelto"
    fecha_registro = Column(DateTime, default=datetime.utcnow)