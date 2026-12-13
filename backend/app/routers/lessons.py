"""Rotas de aulas e do diário de aula: /lessons

User stories: US-05 (registrar aula), US-06 e US-13 (fechar a aula),
US-15 e US-16 (mensagens prontas). Spec: docs/02-prd/prd-dia-a-dia.md
"""

from datetime import date, datetime, time, timedelta
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlmodel import Session

from app import messages
from app.clock import get_now
from app.database import get_session
from app.models import (
    Lesson,
    LessonClose,
    LessonCreate,
    LessonPublic,
    LessonStatus,
    LessonWithStudent,
    MessageKind,
    MessagePublic,
    Student,
)
from app.queries import lessons_with_student

router = APIRouter(prefix="/lessons", tags=["lessons"])

SessionDep = Annotated[Session, Depends(get_session)]
NowDep = Annotated[datetime, Depends(get_now)]


def get_lesson_or_404(session: Session, lesson_id: int) -> Lesson:
    lesson = session.get(Lesson, lesson_id)
    if lesson is None:
        raise HTTPException(status_code=404, detail="Aula não encontrada")
    return lesson


@router.post("", response_model=LessonPublic, status_code=status.HTTP_201_CREATED)
def create_lesson(lesson_in: LessonCreate, session: SessionDep):
    """Agenda uma aula (US-05). Toda aula nasce com status 'agendada'."""
    if session.get(Student, lesson_in.student_id) is None:
        raise HTTPException(status_code=404, detail="Aluno não encontrado")
    lesson = Lesson.model_validate(lesson_in)
    session.add(lesson)
    session.commit()
    session.refresh(lesson)
    return lesson


@router.get("", response_model=list[LessonWithStudent])
def list_lessons(
    session: SessionDep,
    now: NowDep,
    start: Annotated[date | None, Query(description="Primeiro dia (AAAA-MM-DD). Padrão: hoje")] = None,
    days: Annotated[int, Query(ge=1, le=31)] = 7,
):
    """Lista as aulas de um período, por horário (a semana, por padrão)."""
    first_day = start or now.date()
    period_start = datetime.combine(first_day, time.min)
    period_end = period_start + timedelta(days=days)
    return lessons_with_student(
        session,
        Lesson.starts_at >= period_start,
        Lesson.starts_at < period_end,
    )


@router.patch("/{lesson_id}/close", response_model=LessonPublic)
def close_lesson(lesson_id: int, record: LessonClose, session: SessionDep, now: NowDep):
    """Fecha a aula: status, o que trabalhamos, dever e nota privada (US-13).

    Fechar de novo uma aula já fechada corrige o registro.
    """
    lesson = get_lesson_or_404(session, lesson_id)
    lesson.sqlmodel_update(record.model_dump())
    lesson.closed_at = now
    session.add(lesson)
    session.commit()
    session.refresh(lesson)
    return lesson


@router.patch("/{lesson_id}/reopen", response_model=LessonPublic)
def reopen_lesson(lesson_id: int, session: SessionDep):
    """Desfaz o fechamento: a aula volta a ser 'agendada' e o registro é apagado.

    É o que o botão Desfazer chama logo depois de fechar uma aula.
    """
    lesson = get_lesson_or_404(session, lesson_id)
    lesson.sqlmodel_update(
        {
            "status": LessonStatus.SCHEDULED,
            "content": None,
            "homework": None,
            "private_note": None,
            "closed_at": None,
        }
    )
    session.add(lesson)
    session.commit()
    session.refresh(lesson)
    return lesson


@router.get("/{lesson_id}/message", response_model=MessagePublic)
def lesson_message(lesson_id: int, kind: MessageKind, session: SessionDep, now: NowDep):
    """Mensagem pronta para o WhatsApp: lembrete (US-15) ou resumo da aula (US-16)."""
    lesson = get_lesson_or_404(session, lesson_id)
    student = session.get(Student, lesson.student_id)

    if kind == MessageKind.REMINDER:
        if lesson.status != LessonStatus.SCHEDULED:
            raise HTTPException(status_code=409, detail="Esta aula já foi fechada")
        text = messages.reminder_text(student.name, lesson.starts_at, today=now.date())
    else:
        if not (lesson.content or lesson.homework):
            raise HTTPException(
                status_code=409,
                detail="Registre o que vocês trabalharam ou o dever antes de gerar o resumo",
            )
        # A nota privada não é passada para a função: ela nunca vai para o aluno
        text = messages.summary_text(student.name, lesson.content, lesson.homework)

    return MessagePublic(kind=kind, text=text, whatsapp_url=messages.whatsapp_url(student.phone, text))
