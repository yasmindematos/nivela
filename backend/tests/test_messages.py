"""Testes das mensagens prontas (US-15 e US-16, ADR-0007).

Os primeiros testam as funções puras de app/messages.py, sem API.
Os últimos passam pela API. Agora é segunda, 14/12/2026, 12:00.
"""

from datetime import date, datetime

import pytest

from app import messages

TODAY = date(2026, 12, 14)


@pytest.mark.parametrize(
    ("phone", "expected"),
    [
        ("(11) 98765-4321", "5511987654321"),  # celular: DDD + 9 dígitos
        ("11 3333-4444", "551133334444"),  # fixo: DDD + 8 dígitos
        ("+55 11 98765-4321", "5511987654321"),  # já com o código do país
        ("+1 415 555 0100", "14155550100"),  # outro país: não coloca 55
        ("98765-4321", None),  # sem DDD
        ("", None),
        (None, None),
    ],
)
def test_normalize_phone(phone, expected):
    assert messages.normalize_phone(phone) == expected


@pytest.mark.parametrize(
    ("starts_at", "expected"),
    [
        (datetime(2026, 12, 14, 18, 30), "hoje"),
        (datetime(2026, 12, 15, 9, 0), "amanhã"),
        (datetime(2026, 12, 17, 9, 0), "na quinta, 17/12"),
        (datetime(2026, 12, 19, 9, 0), "no sábado, 19/12"),
    ],
)
def test_when_label(starts_at, expected):
    assert messages.when_label(starts_at, TODAY) == expected


def test_reminder_uses_first_name_day_and_time():
    text = messages.reminder_text("Ana Souza", datetime(2026, 12, 15, 9, 0), TODAY)

    assert text == "Oi, Ana! Passando para lembrar da nossa aula amanhã às 09:00. Até lá!"


def test_whatsapp_url_encodes_the_text():
    url = messages.whatsapp_url("(11) 98765-4321", "Oi, Ana!\nTudo bem?")

    assert url == "https://wa.me/5511987654321?text=Oi%2C%20Ana%21%0ATudo%20bem%3F"


def test_whatsapp_url_is_none_without_a_valid_phone():
    assert messages.whatsapp_url(None, "Oi") is None


# --- Pela API -------------------------------------------------------------


def test_summary_never_includes_the_private_note(client, make_student, make_lesson, close_lesson):
    lesson_id = make_lesson(make_student("Ana Souza"), "2026-12-14T10:00:00")
    close_lesson(
        lesson_id,
        content="Present perfect",
        homework="Unidade 5, exercício 3",
        private_note="Está ansiosa com a entrevista",
    )

    response = client.get(f"/lessons/{lesson_id}/message", params={"kind": "summary"})

    assert response.status_code == 200
    message = response.json()
    assert message["text"] == (
        "Oi, Ana! Resumo da nossa aula:\n"
        "• O que trabalhamos: Present perfect\n"
        "• Dever de casa: Unidade 5, exercício 3\n"
        "Qualquer dúvida, é só me chamar."
    )
    assert "ansiosa" not in message["text"]
    assert "ansiosa" not in message["whatsapp_url"]
    assert message["whatsapp_url"].startswith("https://wa.me/5511987654321?text=")


def test_summary_needs_content_or_homework(client, make_student, make_lesson, close_lesson):
    lesson_id = make_lesson(make_student(), "2026-12-14T10:00:00")
    close_lesson(lesson_id, status="missed")

    response = client.get(f"/lessons/{lesson_id}/message", params={"kind": "summary"})

    assert response.status_code == 409


def test_reminder_for_a_scheduled_lesson(client, make_student, make_lesson):
    lesson_id = make_lesson(make_student("Diego Ferreira"), "2026-12-15T09:00:00")

    message = client.get(f"/lessons/{lesson_id}/message", params={"kind": "reminder"}).json()

    assert message["kind"] == "reminder"
    assert message["text"] == "Oi, Diego! Passando para lembrar da nossa aula amanhã às 09:00. Até lá!"


def test_reminder_for_a_closed_lesson_returns_409(client, make_student, make_lesson, close_lesson):
    lesson_id = make_lesson(make_student(), "2026-12-14T10:00:00")
    close_lesson(lesson_id)

    response = client.get(f"/lessons/{lesson_id}/message", params={"kind": "reminder"})

    assert response.status_code == 409


def test_message_without_phone_has_no_whatsapp_link(client, make_student, make_lesson):
    lesson_id = make_lesson(make_student(phone=None), "2026-12-15T09:00:00")

    message = client.get(f"/lessons/{lesson_id}/message", params={"kind": "reminder"}).json()

    assert message["whatsapp_url"] is None
    assert message["text"].startswith("Oi, Ana!")
