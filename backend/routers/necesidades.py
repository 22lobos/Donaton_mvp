from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

import models
import schemas
from database import get_db

router = APIRouter(
    prefix="/necesidades",
    tags=["Necesidades"]
)


# RF001 + RF002: Registrar necesidad (simula sincronización desde terreno)
@router.post("/", response_model=schemas.NecesidadResponse)
def crear_necesidad(necesidad: schemas.NecesidadCreate, db: Session = Depends(get_db)):
    nueva = models.Necesidad(**necesidad.model_dump())
    db.add(nueva)
    db.commit()
    db.refresh(nueva)
    return nueva


# Listar todas las necesidades
@router.get("/", response_model=List[schemas.NecesidadResponse])
def listar_necesidades(db: Session = Depends(get_db)):
    return db.query(models.Necesidad).all()


# Listar solo las pendientes (las que el Motor de Match usará)
@router.get("/pendientes", response_model=List[schemas.NecesidadResponse])
def listar_pendientes(db: Session = Depends(get_db)):
    return db.query(models.Necesidad).filter(models.Necesidad.estado == "pendiente").all()


# Obtener una necesidad específica
@router.get("/{necesidad_id}", response_model=schemas.NecesidadResponse)
def obtener_necesidad(necesidad_id: int, db: Session = Depends(get_db)):
    necesidad = db.query(models.Necesidad).filter(models.Necesidad.id == necesidad_id).first()
    if not necesidad:
        raise HTTPException(status_code=404, detail="Necesidad no encontrada")
    return necesidad