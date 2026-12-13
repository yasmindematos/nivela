# Modelo de dados

```mermaid
erDiagram
    TEACHER ||--o{ STUDENT : tem
    TEACHER ||--o{ LESSON : ministra
    TEACHER ||--o{ PAYMENT : recebe
    STUDENT ||--o{ LESSON : assiste
    STUDENT ||--o{ PAYMENT : faz

    TEACHER {
        int id PK
        string name
        string email UK
        string password_hash
        datetime created_at
    }
    STUDENT {
        int id PK
        int teacher_id FK
        string name
        string email
        string phone
        string language
        string level "A1..C2"
        string goal
        bool archived
        datetime created_at
    }
    LESSON {
        int id PK
        int teacher_id FK
        int student_id FK
        datetime starts_at
        int duration_minutes
        string status "scheduled|done|missed|rescheduled"
        string notes "conteúdo dado"
    }
    PAYMENT {
        int id PK
        int teacher_id FK
        int student_id FK
        decimal amount
        date paid_at
        string reference_month "AAAA-MM"
    }
```

## Decisões

- **`teacher_id` em todas as tabelas**, inclusive `LESSON` e `PAYMENT` (mesmo podendo chegar ao professor via `STUDENT`). Fica mais simples e seguro filtrar. Ver [ADR-0004](adr/0004-multi-tenancy-teacher-id.md).
- **Arquivar em vez de apagar alunos** (`archived`): preserva histórico de aulas e pagamentos.
- **`reference_month`** no pagamento: resolve a pergunta "quem não pagou este mês?" com uma consulta simples.
- **Valores em `decimal`**, nunca `float`: dinheiro não pode ter erro de arredondamento.

## Status atual

| Tabela | Implementada? | Semana prevista |
|---|---|---|
| STUDENT | ✅ (sem `teacher_id` ainda) | 1 |
| TEACHER | ⬜ | 3 |
| LESSON | ⬜ | 4 |
| PAYMENT | ⬜ | 5 |
