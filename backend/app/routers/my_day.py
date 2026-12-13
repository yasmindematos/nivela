"""Rota do Meu dia: /my-day (US-11 e US-12)

A tela inicial da professora: as aulas de hoje, a próxima aula com o que
ficou da última ("onde vocês pararam") e as aulas que faltam fechar.
Os pagamentos pendentes entram aqui na semana 5, quando existirem.
"""

from datetime import datetime, time, timedelta
from typing import Annotated

from fastapi import APIRouter, Depends
from sqlmodel import Session

from app.clock import get_now
from app.database import get_session
from app.models import LastRecord, Lesson, LessonStatus, LessonWithStudent, MyDay, NextLesson
from app.queries import last_done_lesson, lessons_with_student

router = APIRouter(prefix="/my-day", tags=["my-day"])

SessionDep = Annotated[Session, Depends(get_session)]
NowDep = Annotated[datetime, Depends(get_now)]


def ends_at(lesson: LessonWithStudent) -> datetime:
    return lesson.starts_at + timedelta(minutes=lesson.duration_minutes)


@router.get("", response_model=MyDay)
def my_day(session: SessionDep, now: NowDep):
    day_start = datetime.combine(now.date(), time.min)
    day_end = day_start + timedelta(days=1)

    today = lessons_with_student(session, Lesson.starts_at >= day_start, Lesson.starts_at < day_end)

    # Pendências: aulas que já terminaram e ninguém fechou, de hoje ou de dias anteriores
    started = lessons_with_student(
        session,
        Lesson.status == LessonStatus.SCHEDULED,
        Lesson.starts_at <= now,
    )
    to_close = [lesson for lesson in started if ends_at(lesson) <= now]

    # Próxima aula: a primeira agendada de hoje que ainda não terminou
    upcoming = [
        lesson for lesson in today if lesson.status == LessonStatus.SCHEDULED and ends_at(lesson) > now
    ]
    next_lesson = None
    if upcoming:
        lesson = upcoming[0]
        previous = last_done_lesson(session, lesson.student_id, before=lesson.starts_at)
        last_record = None
        if previous is not None:
            last_record = LastRecord(
                lesson_id=previous.id,
                held_on=previous.starts_at.date(),
                content=previous.content,
                homework=previous.homework,
                private_note=previous.private_note,  # aparece só para a professora, com "Só você vê"
            )
        next_lesson = NextLesson(
            lesson=lesson,
            in_progress=lesson.starts_at <= now,
            last_record=last_record,
        )

    return MyDay(day=now.date(), lessons=today, next_lesson=next_lesson, to_close=to_close)
