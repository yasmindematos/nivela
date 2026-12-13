"""Testes da API de alunos.

Rodar:  pytest
Cada teste segue o padrão Arrange (prepara), Act (executa), Assert (confere).
"""


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_create_student(client):
    response = client.post(
        "/students",
        json={"name": "Ana Souza", "language": "Inglês", "level": "B1"},
    )

    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "Ana Souza"
    assert data["level"] == "B1"
    assert data["archived"] is False
    assert "id" in data


def test_create_student_requires_name(client):
    response = client.post("/students", json={"name": ""})
    assert response.status_code == 422  # erro de validação


def test_create_student_rejects_invalid_level(client):
    response = client.post("/students", json={"name": "Bia", "level": "Z9"})
    assert response.status_code == 422


def test_list_students_sorted_by_name(client):
    client.post("/students", json={"name": "Carlos"})
    client.post("/students", json={"name": "Ana"})

    response = client.get("/students")

    assert response.status_code == 200
    names = [s["name"] for s in response.json()]
    assert names == ["Ana", "Carlos"]


def test_get_student(client):
    created = client.post("/students", json={"name": "Duda"}).json()

    response = client.get(f"/students/{created['id']}")

    assert response.status_code == 200
    assert response.json()["name"] == "Duda"


def test_get_student_not_found(client):
    response = client.get("/students/999")
    assert response.status_code == 404
