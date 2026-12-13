"""Configuração compartilhada dos testes.

Cada teste recebe um banco SQLite novo, em memória: rápido e sem interferir
no banco de desenvolvimento. O relógio da API fica parado em NOW, para os
testes de data darem sempre o mesmo resultado.
"""

from datetime import datetime

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, SQLModel, create_engine
from sqlmodel.pool import StaticPool

from app.clock import get_now
from app.database import get_session
from app.main import app

# Uma segunda-feira, ao meio-dia (hora local, sem fuso)
NOW = datetime(2026, 12, 14, 12, 0)


@pytest.fixture
def now():
    return NOW


# Atalhos para preparar dados nos testes (a parte "Arrange" do AAA)


@pytest.fixture
def make_student(client):
    def _make(name="Ana Souza", phone="(11) 98765-4321", level="B1"):
        response = client.post(
            "/students",
            json={"name": name, "phone": phone, "language": "Inglês", "level": level},
        )
        assert response.status_code == 201, response.text
        return response.json()["id"]

    return _make


@pytest.fixture
def make_lesson(client):
    def _make(student_id, starts_at, minutes=60):
        response = client.post(
            "/lessons",
            json={"student_id": student_id, "starts_at": starts_at, "duration_minutes": minutes},
        )
        assert response.status_code == 201, response.text
        return response.json()["id"]

    return _make


@pytest.fixture
def close_lesson(client):
    def _close(lesson_id, status="done", **record):
        response = client.patch(f"/lessons/{lesson_id}/close", json={"status": status, **record})
        assert response.status_code == 200, response.text
        return response.json()

    return _close


@pytest.fixture
def client():
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    SQLModel.metadata.create_all(engine)

    def get_session_override():
        with Session(engine) as session:
            yield session

    # troca o banco "de verdade" pelo banco de teste
    app.dependency_overrides[get_session] = get_session_override
    app.dependency_overrides[get_now] = lambda: NOW  # relógio parado
    yield TestClient(app)
    app.dependency_overrides.clear()
