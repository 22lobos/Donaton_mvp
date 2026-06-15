from pydantic import BaseModel
from datetime import datetime


class NecesidadCreate(BaseModel):
    comuna: str
    tipo_item: str
    cantidad: int
    urgencia: str


class NecesidadResponse(BaseModel):
    id: int
    comuna: str
    tipo_item: str
    cantidad: int
    urgencia: str
    estado: str
    fecha_registro: datetime

    class Config:
        from_attributes = True