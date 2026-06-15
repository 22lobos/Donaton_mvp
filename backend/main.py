from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

import models
from database import engine
from routers import necesidades

# Crea las tablas en la base de datos si no existen
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="DONATON API - Servicio Necesidades")

# Permite que el frontend (React) se conecte sin problemas de CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(necesidades.router)


@app.get("/")
def root():
    return {"mensaje": "API DONATON - Servicio de Necesidades operativo"}