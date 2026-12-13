"""Consultas de aulas usadas por mais de uma rota.

Ficam aqui para que /lessons, /students/{id}/diary e /my-day montem as
respostas do mesmo jeito.
"""

from sqlmodel import Session, select

from app.models import Lesson, LessonStatus, LessonWithStudent, Student


def with_student(lesson: Lesson, student: Student) -> LessonWithStudent:
    return LessonWithStudent(
        **lesson.model_dump(),
        student_name=student.name,
        student_level=student.level,
    )


def lessons_with_student(session: Session, *conditions, newest_first: bool = False) -> list[LessonWithStudent]:
    """Busca aulas (com o aluno de cada uma) que atendem às condições."""
    order = Lesson.starts_at.desc() if newest_first else Lesson.starts_at
    query = select(Lesson, Student).join(Student, Lesson.student_id == Student.id).order_by(order)
    if conditions:
        query = query.where(*conditions)
    return [with_student(lesson, student) for lesson, student in session.exec(query).all()]


def last_done_lesson(session: Session, student_id: int, before) -> Lesson | None:
    """A última aula realizada do aluno antes de um horário ('onde vocês pararam')."""
    query = (
        select(Lesson)
        .where(
            Lesson.student_id == student_id,
            Lesson.status == LessonStatus.DONE,
            Lesson.starts_at < before,
        )
        .order_by(Lesson.starts_at.desc())
    )
    return session.exec(query).first()
