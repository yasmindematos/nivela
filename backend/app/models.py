"""Modelos de dados (tabelas) e esquemas da API.

Padrão usado (recomendado pelo SQLModel):
- StudentBase:   campos comuns
- Student:       a tabela no banco (table=True)
- StudentCreate: o que a API aceita ao criar um aluno
- StudentPublic: o que a API devolve

Separar assim evita que o cliente da API envie campos que não deveria (como o id).
Modelo completo planejado: docs/04-arquitetura/modelo-de-dados.md
"""

from datetime import date, datetime, timezone
from enum import Enum

from pydantic import NaiveDatetime, field_validator
from sqlmodel import Field, SQLModel


class CefrLevel(str, Enum):
    """Níveis do Quadro Europeu Comum de Referência para Línguas."""

    A1 = "A1"
    A2 = "A2"
    B1 = "B1"
    B2 = "B2"
    C1 = "C1"
    C2 = "C2"


class StudentBase(SQLModel):
    name: str = Field(min_length=1, max_length=120)
    email: str | None = Field(default=None, max_length=254)
    phone: str | None = Field(default=None, max_length=30)
    language: str | None = Field(default=None, max_length=40)
    level: CefrLevel | None = None
    goal: str | None = Field(default=None, max_length=500)


class Student(StudentBase, table=True):
    id: int | None = Field(default=None, primary_key=True)
    archived: bool = False
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    # TODO (semana 4): adicionar teacher_id para multi-tenancy (ADR-0004)


class StudentCreate(StudentBase):
    pass


class StudentPublic(StudentBase):
    id: int
    archived: bool
    created_at: datetime


# ---------------------------------------------------------------------------
# Aulas e diário de aula (US-05, US-06, US-13, US-14)
# Decisão de modelagem: docs/04-arquitetura/adr/0006-diario-na-tabela-de-aulas.md
# ---------------------------------------------------------------------------


class LessonStatus(str, Enum):
    SCHEDULED = "scheduled"  # agendada
    DONE = "done"  # realizada
    MISSED = "missed"  # falta
    RESCHEDULED = "rescheduled"  # remarcada


def _clean_text(value: str | None) -> str | None:
    """Tira espaços das pontas; texto vazio vira None (campo não preenchido)."""
    if value is None:
        return None
    value = value.strip()
    return value or None


class LessonBase(SQLModel):
    student_id: int = Field(foreign_key="student.id")
    # Hora local da professora, sem fuso ("14:00" é 14:00 no relógio dela).
    # NaiveDatetime recusa horário com fuso (erro 422) em vez de converter
    # em silêncio para o fuso errado. Ver ADR-0006.
    starts_at: NaiveDatetime
    duration_minutes: int = Field(default=60, ge=15, le=240)


class Lesson(LessonBase, table=True):
    id: int | None = Field(default=None, primary_key=True)
    status: LessonStatus = LessonStatus.SCHEDULED
    # Diário: preenchido quando a professora fecha a aula
    content: str | None = Field(default=None, max_length=2000)  # o que trabalhamos
    homework: str | None = Field(default=None, max_length=1000)  # dever de casa
    private_note: str | None = Field(default=None, max_length=1000)  # só a professora vê
    closed_at: NaiveDatetime | None = None  # hora local em que a aula foi fechada
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    # TODO (semana 4): adicionar teacher_id para multi-tenancy (ADR-0004)


class LessonCreate(LessonBase):
    pass


class LessonClose(SQLModel):
    """O que a professora envia ao fechar uma aula (US-13)."""

    status: LessonStatus
    content: str | None = Field(default=None, max_length=2000)
    homework: str | None = Field(default=None, max_length=1000)
    private_note: str | None = Field(default=None, max_length=1000)

    @field_validator("status")
    @classmethod
    def must_be_final_status(cls, value: LessonStatus) -> LessonStatus:
        if value == LessonStatus.SCHEDULED:
            raise ValueError("Para fechar a aula, escolha realizada, falta ou remarcada")
        return value

    @field_validator("content", "homework", "private_note")
    @classmethod
    def clean(cls, value: str | None) -> str | None:
        return _clean_text(value)


class LessonPublic(LessonBase):
    id: int
    status: LessonStatus
    content: str | None
    homework: str | None
    private_note: str | None
    closed_at: NaiveDatetime | None
    created_at: datetime


class LessonWithStudent(LessonPublic):
    """Aula com o nome e o nível do aluno, para as listas não precisarem de outra chamada."""

    student_name: str
    student_level: CefrLevel | None


# ---------------------------------------------------------------------------
# Meu dia (US-11, US-12)
# ---------------------------------------------------------------------------


class LastRecord(SQLModel):
    """'Onde vocês pararam': o registro da última aula realizada do aluno."""

    lesson_id: int
    held_on: date
    content: str | None
    homework: str | None
    private_note: str | None


class NextLesson(SQLModel):
    lesson: LessonWithStudent
    in_progress: bool  # True se a aula já começou e ainda não terminou ("Agora")
    last_record: LastRecord | None


class MyDay(SQLModel):
    day: date
    lessons: list[LessonWithStudent]  # todas as aulas de hoje, por horário
    next_lesson: NextLesson | None
    to_close: list[LessonWithStudent]  # já terminaram e continuam agendadas


# ---------------------------------------------------------------------------
# Mensagens prontas (US-15, US-16). Ver ADR-0007.
# ---------------------------------------------------------------------------


class MessageKind(str, Enum):
    REMINDER = "reminder"  # lembrete de aula
    SUMMARY = "summary"  # resumo da aula


class MessagePublic(SQLModel):
    kind: MessageKind
    text: str
    whatsapp_url: str | None  # None quando o aluno não tem telefone válido


# ---------------------------------------------------------------------------
# Painel do mês (E8: US-18 a US-21). Ver docs/02-prd/prd-painel.md
# ---------------------------------------------------------------------------


class WeekSummary(SQLModel):
    """Uma semana do mês (segunda a domingo, cortada nas pontas do mês)."""

    start: date
    end: date
    done: int
    missed: int
    rescheduled: int


class LessonSummary(SQLModel):
    done: int  # realizadas
    missed: int  # faltas
    rescheduled: int  # remarcadas
    to_close: int  # já terminaram e continuam agendadas
    missed_rate: float | None  # faltas / (realizadas + faltas); None sem aulas
    recorded: int  # realizadas com conteúdo ou dever anotado
    recorded_rate: float | None  # recorded / done; None sem aulas realizadas


class LevelCount(SQLModel):
    level: CefrLevel | None  # None = aluno sem nível informado
    count: int


class StudentSummary(SQLModel):
    active: int
    levels: list[LevelCount]  # de A1 a C2, sempre nessa ordem


class AttentionReason(str, Enum):
    MISSED_IN_A_ROW = "missed_in_a_row"  # faltou nas últimas aulas seguidas
    NO_RECENT_LESSON = "no_recent_lesson"  # sem aula há muitos dias e nada agendado


class AttentionItem(SQLModel):
    student_id: int
    student_name: str
    reason: AttentionReason
    value: int  # quantas faltas seguidas, ou há quantos dias não tem aula


class Dashboard(SQLModel):
    month: str  # "2026-12"
    lessons: LessonSummary  # só o mês escolhido
    weeks: list[WeekSummary]  # só o mês escolhido
    students: StudentSummary  # sempre hoje, independente do mês
    attention: list[AttentionItem]  # sempre hoje, independente do mês
