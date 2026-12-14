"""Testes do Painel do mês (/dashboard).

O relógio está parado em segunda, 14/12/2026, 12:00 (ver conftest.py).
"""

WEEKS_DEC_2026 = [
    ("2026-12-01", "2026-12-06"),  # 1º de dezembro é uma terça: a primeira semana é curta
    ("2026-12-07", "2026-12-13"),
    ("2026-12-14", "2026-12-20"),
    ("2026-12-21", "2026-12-27"),
    ("2026-12-28", "2026-12-31"),
]


def test_empty_dashboard_uses_current_month(client):
    response = client.get("/dashboard")

    assert response.status_code == 200
    body = response.json()
    assert body["month"] == "2026-12"
    assert body["lessons"] == {
        "done": 0,
        "missed": 0,
        "rescheduled": 0,
        "to_close": 0,
        "missed_rate": None,  # sem aulas não há taxa (e nada de dividir por zero)
        "recorded": 0,
        "recorded_rate": None,
    }
    assert [(w["start"], w["end"]) for w in body["weeks"]] == WEEKS_DEC_2026
    assert body["students"]["active"] == 0
    assert body["attention"] == []


def test_month_summary_counts_each_status(client, make_student, make_lesson, close_lesson):
    ana = make_student()
    close_lesson(make_lesson(ana, "2026-12-01T09:00"), content="Present perfect")
    close_lesson(make_lesson(ana, "2026-12-03T09:00"), homework="Exercício 3")
    close_lesson(make_lesson(ana, "2026-12-08T09:00"))  # realizada, mas sem registro
    close_lesson(make_lesson(ana, "2026-12-10T09:00"), status="missed")
    close_lesson(make_lesson(ana, "2026-12-11T09:00"), status="rescheduled")
    make_lesson(ana, "2026-12-14T08:00")  # terminou às 09:00 e ninguém fechou
    make_lesson(ana, "2026-12-14T18:00")  # ainda vai acontecer
    close_lesson(make_lesson(ana, "2026-11-30T09:00"))  # novembro: fica de fora

    body = client.get("/dashboard").json()

    lessons = body["lessons"]
    assert (lessons["done"], lessons["missed"], lessons["rescheduled"]) == (3, 1, 1)
    assert lessons["to_close"] == 1
    assert lessons["missed_rate"] == 0.25  # 1 falta / (3 realizadas + 1 falta)
    assert lessons["recorded"] == 2  # conteúdo ou dever conta como registro
    assert lessons["recorded_rate"] == 0.667

    weeks = body["weeks"]
    assert (weeks[0]["done"], weeks[0]["missed"], weeks[0]["rescheduled"]) == (2, 0, 0)
    assert (weeks[1]["done"], weeks[1]["missed"], weeks[1]["rescheduled"]) == (1, 1, 1)
    assert (weeks[2]["done"], weeks[2]["missed"], weeks[2]["rescheduled"]) == (0, 0, 0)


def test_month_parameter_picks_another_month(client, make_student, make_lesson, close_lesson):
    ana = make_student()
    close_lesson(make_lesson(ana, "2026-11-30T09:00"))
    close_lesson(make_lesson(ana, "2026-12-01T09:00"))

    body = client.get("/dashboard", params={"month": "2026-11"}).json()

    assert body["month"] == "2026-11"
    assert body["lessons"]["done"] == 1
    weeks = [(w["start"], w["end"]) for w in body["weeks"]]
    assert len(weeks) == 6  # 1º de novembro de 2026 é um domingo
    assert weeks[0] == ("2026-11-01", "2026-11-01")
    assert weeks[-1] == ("2026-11-30", "2026-11-30")


def test_invalid_month_is_rejected(client):
    assert client.get("/dashboard", params={"month": "2026-13"}).status_code == 422
    assert client.get("/dashboard", params={"month": "dezembro"}).status_code == 422


def test_students_by_level_keeps_cefr_order(client, make_student):
    make_student(name="Ana", level="B1")
    make_student(name="Bia", level="B1")
    make_student(name="Caio", level="C1")
    make_student(name="Davi", level=None)

    students = client.get("/dashboard").json()["students"]

    assert students["active"] == 4
    assert [(item["level"], item["count"]) for item in students["levels"]] == [
        ("A1", 0),
        ("A2", 0),
        ("B1", 2),
        ("B2", 0),
        ("C1", 1),
        ("C2", 0),
        (None, 1),  # sem nível informado aparece por último
    ]


def test_attention_lists_students_at_risk(client, make_student, make_lesson, close_lesson):
    felipe = make_student(name="Felipe Araújo")
    close_lesson(make_lesson(felipe, "2026-12-03T09:00"))
    close_lesson(make_lesson(felipe, "2026-12-07T09:00"), status="missed")
    close_lesson(make_lesson(felipe, "2026-12-10T09:00"), status="missed")
    close_lesson(make_lesson(felipe, "2026-12-12T09:00"), status="rescheduled")  # não quebra a sequência

    carla = make_student(name="Carla Mendes")
    close_lesson(make_lesson(carla, "2026-11-24T10:00"))  # 20 dias atrás, nada agendado

    bruno = make_student(name="Bruno Lima")
    close_lesson(make_lesson(bruno, "2026-11-20T10:00"))
    make_lesson(bruno, "2026-12-16T10:00")  # sumiu, mas já tem aula marcada: tudo bem

    diego = make_student(name="Diego Ferreira")
    close_lesson(make_lesson(diego, "2026-12-11T10:00"))  # aula recente

    make_student(name="Paula Nova")  # nunca teve aula: aluna nova, não aluna sumindo

    attention = client.get("/dashboard").json()["attention"]

    assert [(item["student_name"], item["reason"], item["value"]) for item in attention] == [
        ("Felipe Araújo", "missed_in_a_row", 2),
        ("Carla Mendes", "no_recent_lesson", 20),
    ]
