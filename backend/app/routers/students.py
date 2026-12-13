"""Rotas de alunos: /students

User stories: US-03 (cadastrar) e parte da US-04 (listar).
Na semana 2 você vai adicionar: editar (PATCH) e arquivar.
"""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select

from app.database import get_session
from app.models import Lesson, LessonStatus, LessonWithStudent, Student, StudentCreate, StudentPublic
from app.queries import lessons_with_student

router = APIRouter(prefix="/students", tags=["students"])

SessionDep = Annotated[Session, Depends(get_session)]


@router.get("", response_model=list[StudentPublic])
def list_students(session: SessionDep, include_archived: bool = False):
    """Lista os alunos, por padrão só os ativos."""
    query = select(Student).order_by(Student.name)
    if not include_archived:
        query = query.where(Student.archived == False)  # noqa: E712 (sintaxe do SQLAlchemy)
    return session.exec(query).all()


@router.post("", response_model=StudentPublic, status_code=status.HTTP_201_CREATED)
def create_student(student_in: StudentCreate, session: SessionDep):
    """Cadastra um aluno novo."""
    student = Student.model_validate(student_in)
    session.add(student)
    session.commit()
    session.refresh(student)  # busca de volta o id gerado pelo banco
    return student


@router.get("/{student_id}", response_model=StudentPublic)
def get_student(student_id: int, session: SessionDep):
    """Busca um aluno pelo id."""
    student = session.get(Student, student_id)
    if student is None:
        raise HTTPException(status_code=404, detail="Aluno não encontrado")
    return student


@router.get("/{student_id}/diary", response_model=list[LessonWithStudent])
def student_diary(student_id: int, session: SessionDep):
    """Diário do aluno: as aulas já fechadas, da mais recente para a mais antiga (US-14).

    Faltas e remarcações também aparecem, para o histórico ficar completo.
    """
    if session.get(Student, student_id) is None:
        raise HTTPException(status_code=404, detail="Aluno não encontrado")
    return lessons_with_student(
        session,
        Lesson.student_id == student_id,
        Lesson.status != LessonStatus.SCHEDULED,
        newest_first=True,
    )
