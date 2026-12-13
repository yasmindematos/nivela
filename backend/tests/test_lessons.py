"""Testes das aulas e do diário de aula (US-05, US-06, US-13, US-14).

O relógio da API está parado em segunda, 14/12/2026, 12:00 (ver conftest.py).
"""


def test_create_lesson_starts_scheduled(client, make_student):
    student_id = make_student()

    response = client.post(
        "/lessons",
        json={"student_id": student_id, "starts_at": "2026-12-14T14:00:00", "duration_minutes": 60},
    )

    assert response.status_code == 201
    lesson = response.json()
    assert lesson["status"] == "scheduled"
    assert lesson["content"] is None
    assert lesson["closed_at"] is None


def test_create_lesson_for_unknown_student_returns_404(client):
    response = client.post("/lessons", json={"student_id": 999, "starts_at": "2026-12-14T14:00:00"})
    assert response.status_code == 404


def test_create_lesson_rejects_time_with_timezone(client, make_student):
    # ADR-0006: horário local, sem fuso. Com fuso, recusamos em vez de converter
    student_id = make_student()

    response = client.post("/lessons", json={"student_id": student_id, "starts_at": "2026-12-14T14:00:00Z"})

    assert response.status_code == 422


def test_list_lessons_of_the_week_in_time_order(client, make_student, make_lesson):
    ana = make_student("Ana Souza")
    diego = make_student("Diego Ferreira")
    make_lesson(ana, "2026-12-16T09:00:00")
    make_lesson(diego, "2026-12-14T18:30:00")
    make_lesson(ana, "2026-12-14T08:00:00")
    make_lesson(diego, "2026-12-22T10:00:00")  # fora da semana

    response = client.get("/lessons", params={"start": "2026-12-14", "days": 7})

    assert response.status_code == 200
    lessons = response.json()
    assert [lesson["starts_at"] for lesson in lessons] == [
        "2026-12-14T08:00:00",
        "2026-12-14T18:30:00",
        "2026-12-16T09:00:00",
    ]
    assert lessons[1]["student_name"] == "Diego Ferreira"


def test_list_lessons_starts_today_by_default(client, make_student, make_lesson):
    student_id = make_student()
    make_lesson(student_id, "2026-12-13T10:00:00")  # ontem: fica de fora
    make_lesson(student_id, "2026-12-14T10:00:00")

    lessons = client.get("/lessons").json()

    assert [lesson["starts_at"] for lesson in lessons] == ["2026-12-14T10:00:00"]


def test_close_lesson_records_the_diary(client, make_student, make_lesson, now):
    lesson_id = make_lesson(make_student(), "2026-12-14T10:00:00")

    response = client.patch(
        f"/lessons/{lesson_id}/close",
        json={
            "status": "done",
            "content": "  Present perfect  ",
            "homework": "Unidade 5, exercício 3",
            "private_note": "   ",
        },
    )

    assert response.status_code == 200
    lesson = response.json()
    assert lesson["status"] == "done"
    assert lesson["content"] == "Present perfect"  # espaços das pontas removidos
    assert lesson["homework"] == "Unidade 5, exercício 3"
    assert lesson["private_note"] is None  # só espaços conta como vazio
    assert lesson["closed_at"] == now.isoformat()


def test_close_lesson_requires_a_final_status(client, make_student, make_lesson):
    lesson_id = make_lesson(make_student(), "2026-12-14T10:00:00")

    response = client.patch(f"/lessons/{lesson_id}/close", json={"status": "scheduled"})

    assert response.status_code == 422


def test_close_unknown_lesson_returns_404(client):
    response = client.patch("/lessons/999/close", json={"status": "done"})
    assert response.status_code == 404


def test_reopen_undoes_the_close(client, make_student, make_lesson, close_lesson):
    lesson_id = make_lesson(make_student(), "2026-12-14T10:00:00")
    close_lesson(lesson_id, content="Present perfect")

    response = client.patch(f"/lessons/{lesson_id}/reopen")

    assert response.status_code == 200
    lesson = response.json()
    assert lesson["status"] == "scheduled"
    assert lesson["content"] is None
    assert lesson["closed_at"] is None


def test_student_diary_is_newest_first_and_skips_open_lessons(client, make_student, make_lesson, close_lesson):
    ana = make_student("Ana Souza")
    other = make_student("Diego Ferreira")
    first = make_lesson(ana, "2026-12-03T14:00:00")
    second = make_lesson(ana, "2026-12-10T14:00:00")
    make_lesson(ana, "2026-12-17T14:00:00")  # ainda agendada: fora do diário
    close_lesson(make_lesson(other, "2026-12-10T09:00:00"), content="Outro aluno")
    close_lesson(first, content="Past simple")
    close_lesson(second, status="missed")

    response = client.get(f"/students/{ana}/diary")

    assert response.status_code == 200
    diary = response.json()
    assert [entry["id"] for entry in diary] == [second, first]
    assert [entry["status"] for entry in diary] == ["missed", "done"]


def test_student_diary_of_unknown_student_returns_404(client):
    response = client.get("/students/999/diary")
    assert response.status_code == 404
