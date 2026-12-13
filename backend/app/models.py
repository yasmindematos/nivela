"""Modelos de dados (tabelas) e esquemas da API.

Padrão usado (recomendado pelo SQLModel):
- StudentBase:   campos comuns
- Student:       a tabela no banco (table=True)
- StudentCreate: o que a API aceita ao criar um aluno
- StudentPublic: o que a API devolve

Separar assim evita que o cliente da API envie campos que não deveria (como o id).
Modelo completo planejado: docs/04-arquitetura/modelo-de-dados.md
"""

from datetime import datetime, timezone
from enum import Enum

from sqlmodel import Field, SQLModel


class CefrLevel(str, Enum):
    """Níveis do Quadro Europeu Comum de Referência para Línguas."""

    A1 = "A1"
    A2 = "A2"
    B1 = "B1"
    B2 = "B2"
    C1 = "C1"
    C2 = "C2"


class StudentBase(SQLModel):
    name: str = Field(min_length=1, max_length=120)
    email: str | None = Field(default=None, max_length=254)
    phone: str | None = Field(default=None, max_length=30)
    language: str | None = Field(default=None, max_length=40)
    level: CefrLevel | None = None
    goal: str | None = Field(default=None, max_length=500)


class Student(StudentBase, table=True):
    id: int | None = Field(default=None, primary_key=True)
    archived: bool = False
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    # TODO (semana 4): adicionar teacher_id para multi-tenancy (ADR-0004)


class StudentCreate(StudentBase):
    pass


class StudentPublic(StudentBase):
    id: int
    archived: bool
    created_at: datetime
