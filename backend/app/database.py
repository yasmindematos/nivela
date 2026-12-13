"""Conexão com o banco de dados.

Em desenvolvimento usamos SQLite (um arquivo local, sem instalar nada).
Em produção, basta definir a variável de ambiente DATABASE_URL com a URL do Postgres.
Veja docs/04-arquitetura/adr/0003-sqlite-dev-postgres-prod.md
"""

import os

from sqlmodel import Session, SQLModel, create_engine

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./aulora.db")

# check_same_thread=False é necessário só para o SQLite funcionar com o FastAPI
connect_args = {"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}
engine = create_engine(DATABASE_URL, connect_args=connect_args)


def create_db_and_tables() -> None:
    """Cria as tabelas que ainda não existem."""
    SQLModel.metadata.create_all(engine)


def get_session():
    """Entrega uma sessão do banco para cada requisição e a fecha no final."""
    with Session(engine) as session:
        yield session
