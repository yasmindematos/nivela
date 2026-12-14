"""Ponto de entrada da API da Nivela.

Rodar em desenvolvimento:   fastapi dev app/main.py
Documentação interativa:    http://localhost:8000/docs
"""

import os
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import create_db_and_tables
from app.routers import dashboard, lessons, my_day, students


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()  # roda uma vez quando o servidor sobe
    yield


app = FastAPI(
    title="Nivela API",
    description="API da Nivela, SaaS fictício de gestão para professores de idiomas.",
    version="0.1.0",
    lifespan=lifespan,
)

# CORS: autoriza o frontend (outro endereço) a chamar esta API
FRONTEND_URL = os.getenv("FRONTEND_URL", "http://localhost:5173")
app.add_middleware(
    CORSMiddleware,
    allow_origins=[FRONTEND_URL],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(students.router)
app.include_router(lessons.router)
app.include_router(my_day.router)
app.include_router(dashboard.router)


@app.get("/health", tags=["infra"])
def health():
    """Usado para checar se a API está no ar (útil no deploy)."""
    return {"status": "ok"}
