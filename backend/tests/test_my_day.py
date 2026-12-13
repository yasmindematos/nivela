"""Testes do Meu dia (US-11 e US-12).

Agora é segunda, 14/12/2026, 12:00 (ver conftest.py).
"""


def test_my_day_shows_next_lesson_with_where_you_left_off(client, make_student, make_lesson, close_lesson):
    ana = make_student("Ana Souza")
    diego = make_student("Diego Ferreira")
    gabriela = make_student("Gabriela Costa")
    joao = make_student("João Pedro Santos")

    last_week = make_lesson(ana, "2026-12-10T14:00:00")
    close_lesson(
        last_week,
        content="Past simple",
        homework="Workbook unidade 4",
        private_note="Revisar a pronúncia do -ed",
    )
    close_lesson(make_lesson(diego, "2026-12-14T08:00:00"), content="Phrasal verbs")
    make_lesson(gabriela, "2026-12-14T10:00:00")  # terminou às 11:00 e ninguém fechou
    make_lesson(ana, "2026-12-14T14:00:00")
    make_lesson(joao, "2026-12-14T18:30:00", minutes=45)

    response = client.get("/my-day")

    assert response.status_code == 200
    day = response.json()
    assert day["day"] == "2026-12-14"
    assert [lesson["student_name"] for lesson in day["lessons"]] == [
        "Diego Ferreira",
        "Gabriela Costa",
        "Ana Souza",
        "João Pedro Santos",
    ]

    next_lesson = day["next_lesson"]
    assert next_lesson["lesson"]["student_name"] == "Ana Souza"
    assert next_lesson["in_progress"] is False
    assert next_lesson["last_record"] == {
        "lesson_id": last_week,
        "held_on": "2026-12-10",
        "content": "Past simple",
        "homework": "Workbook unidade 4",
        "private_note": "Revisar a pronúncia do -ed",
    }

    assert [lesson["student_name"] for lesson in day["to_close"]] == ["Gabriela Costa"]


def test_my_day_lists_older_lessons_still_open(client, make_student, make_lesson):
    student_id = make_student()
    make_lesson(student_id, "2026-12-11T16:00:00")  # sexta passada, nunca fechada

    day = client.get("/my-day").json()

    assert day["lessons"] == []
    assert [lesson["starts_at"] for lesson in day["to_close"]] == ["2026-12-11T16:00:00"]


def test_my_day_marks_a_lesson_in_progress(client, make_student, make_lesson):
    student_id = make_student()
    make_lesson(student_id, "2026-12-14T11:30:00")  # vai até 12:30; agora são 12:00

    day = client.get("/my-day").json()

    assert day["next_lesson"]["in_progress"] is True
    assert day["next_lesson"]["last_record"] is None  # primeira aula com este aluno
    assert day["to_close"] == []


def test_my_day_without_lessons(client):
    day = client.get("/my-day").json()

    assert day == {"day": "2026-12-14", "lessons": [], "next_lesson": None, "to_close": []}
