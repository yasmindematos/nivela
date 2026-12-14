"""Rota do Painel do mês: /dashboard (E8, US-18 a US-21)

O Meu dia responde "o que eu faço hoje?". O Painel responde "como vai o
meu trabalho?": quantas aulas dei no mês, quantas faltas, quantas aulas
ficaram registradas no diário, e quais alunos pedem atenção.

Duas partes, com regras diferentes:
- lessons e weeks: só o mês escolhido em ?month=AAAA-MM (padrão: o mês atual);
- students e attention: sempre a situação de hoje, qualquer que seja o mês.

A receita do mês entra aqui na semana 5, quando os pagamentos existirem.
Definições das métricas: docs/02-prd/prd-painel.md
"""

from collections import defaultdict
from datetime import date, datetime, timedelta
from typing import Annotated

from fastapi import APIRouter, Depends, Query
from sqlmodel import Session, select

from app.clock import get_now
from app.database import get_session
from app.models import (
    AttentionItem,
    AttentionReason,
    CefrLevel,
    Dashboard,
    Lesson,
    LessonStatus,
    LessonSummary,
    LevelCount,
    Student,
    StudentSummary,
    WeekSummary,
)

router = APIRouter(prefix="/dashboard", tags=["dashboard"])

SessionDep = Annotated[Session, Depends(get_session)]
NowDep = Annotated[datetime, Depends(get_now)]

MISSED_IN_A_ROW = 2  # a partir de quantas faltas seguidas o aluno pede atenção
DAYS_WITHOUT_LESSON = 14  # a partir de quantos dias sem aula (e nada agendado)


def month_bounds(month: str) -> tuple[date, date]:
    """'2026-12' -> (1º de dezembro, 1º de janeiro). O fim fica de fora."""
    year, number = (int(part) for part in month.split("-"))
    first = date(year, number, 1)
    next_first = date(year + 1, 1, 1) if number == 12 else date(year, number + 1, 1)
    return first, next_first


def weeks_of(first: date, next_first: date) -> list[tuple[date, date]]:
    """Semanas de segunda a domingo, cortadas no começo e no fim do mês."""
    weeks = []
    start = first
    while start < next_first:
        sunday = start + timedelta(days=6 - start.weekday())  # weekday(): segunda = 0
        end = min(sunday, next_first - timedelta(days=1))
        weeks.append((start, end))
        start = end + timedelta(days=1)
    return weeks


def rate(part: int, whole: int) -> float | None:
    """Proporção com 3 casas; None quando não há base (evita dividir por zero)."""
    return round(part / whole, 3) if whole else None


def summarize_month(lessons: list[Lesson], now: datetime) -> LessonSummary:
    done = [lesson for lesson in lessons if lesson.status == LessonStatus.DONE]
    missed = sum(1 for lesson in lessons if lesson.status == LessonStatus.MISSED)
    rescheduled = sum(1 for lesson in lessons if lesson.status == LessonStatus.RESCHEDULED)
    to_close = sum(
        1
        for lesson in lessons
        if lesson.status == LessonStatus.SCHEDULED
        and lesson.starts_at + timedelta(minutes=lesson.duration_minutes) <= now
    )
    recorded = sum(1 for lesson in done if lesson.content or lesson.homework)
    return LessonSummary(
        done=len(done),
        missed=missed,
        rescheduled=rescheduled,
        to_close=to_close,
        # Remarcada não entra na taxa de faltas: a aula acontece em outro dia
        missed_rate=rate(missed, len(done) + missed),
        recorded=recorded,
        recorded_rate=rate(recorded, len(done)),
    )


def summarize_weeks(lessons: list[Lesson], first: date, next_first: date) -> list[WeekSummary]:
    summaries = []
    for start, end in weeks_of(first, next_first):
        in_week = [lesson for lesson in lessons if start <= lesson.starts_at.date() <= end]
        summaries.append(
            WeekSummary(
                start=start,
                end=end,
                done=sum(1 for lesson in in_week if lesson.status == LessonStatus.DONE),
                missed=sum(1 for lesson in in_week if lesson.status == LessonStatus.MISSED),
                rescheduled=sum(1 for lesson in in_week if lesson.status == LessonStatus.RESCHEDULED),
            )
        )
    return summaries


def summarize_students(students: list[Student]) -> StudentSummary:
    levels = [LevelCount(level=level, count=sum(1 for s in students if s.level == level)) for level in CefrLevel]
    without_level = sum(1 for s in students if s.level is None)
    if without_level:
        levels.append(LevelCount(level=None, count=without_level))
    return StudentSummary(active=len(students), levels=levels)


def needs_attention(students: list[Student], lessons: list[Lesson], now: datetime) -> list[AttentionItem]:
    """Alunos ativos que pedem atenção hoje (US-21).

    - Faltou nas últimas 2 aulas seguidas (remarcadas não contam nem quebram a sequência).
    - Ou: a última aula realizada foi há 14 dias ou mais e não há nenhuma aula agendada.
    Aluno que nunca teve aula realizada não entra: é um aluno novo, não um aluno sumindo.
    """
    by_student: dict[int, list[Lesson]] = defaultdict(list)
    for lesson in lessons:
        by_student[lesson.student_id].append(lesson)

    items = []
    for student in students:
        history = sorted(by_student[student.id], key=lambda lesson: lesson.starts_at, reverse=True)
        closed = [
            lesson
            for lesson in history
            if lesson.starts_at <= now and lesson.status in (LessonStatus.DONE, LessonStatus.MISSED)
        ]

        missed_streak = 0
        for lesson in closed:  # da mais recente para a mais antiga
            if lesson.status != LessonStatus.MISSED:
                break
            missed_streak += 1
        if missed_streak >= MISSED_IN_A_ROW:
            items.append(
                AttentionItem(
                    student_id=student.id,
                    student_name=student.name,
                    reason=AttentionReason.MISSED_IN_A_ROW,
                    value=missed_streak,
                )
            )
            continue  # um motivo por aluno basta

        last_done = next((lesson for lesson in closed if lesson.status == LessonStatus.DONE), None)
        has_next = any(lesson.status == LessonStatus.SCHEDULED and lesson.starts_at > now for lesson in history)
        if last_done and not has_next:
            days = (now.date() - last_done.starts_at.date()).days
            if days >= DAYS_WITHOUT_LESSON:
                items.append(
                    AttentionItem(
                        student_id=student.id,
                        student_name=student.name,
                        reason=AttentionReason.NO_RECENT_LESSON,
                        value=days,
                    )
                )

    # Mais faltas seguidas primeiro; depois, quem está há mais tempo sem aula
    order = {AttentionReason.MISSED_IN_A_ROW: 0, AttentionReason.NO_RECENT_LESSON: 1}
    return sorted(items, key=lambda item: (order[item.reason], -item.value, item.student_name))


@router.get("", response_model=Dashboard)
def dashboard(
    session: SessionDep,
    now: NowDep,
    month: Annotated[str | None, Query(pattern=r"^\d{4}-(0[1-9]|1[0-2])$", examples=["2026-12"])] = None,
):
    month = month or now.strftime("%Y-%m")
    first, next_first = month_bounds(month)

    month_lessons = session.exec(
        select(Lesson).where(
            Lesson.starts_at >= datetime.combine(first, datetime.min.time()),
            Lesson.starts_at < datetime.combine(next_first, datetime.min.time()),
        )
    ).all()

    active = session.exec(select(Student).where(Student.archived == False)).all()  # noqa: E712
    active_ids = [student.id for student in active]
    active_lessons = session.exec(select(Lesson).where(Lesson.student_id.in_(active_ids))).all() if active_ids else []

    return Dashboard(
        month=month,
        lessons=summarize_month(month_lessons, now),
        weeks=summarize_weeks(month_lessons, first, next_first),
        students=summarize_students(active),
        attention=needs_attention(active, active_lessons, now),
    )
