# Architecture Decision Records (ADRs)

Um ADR registra **uma decisão técnica importante**: o contexto, as opções consideradas e o porquê da escolha. Recrutadores e times de engenharia valorizam muito isso, porque mostra raciocínio, não só código.

| Nº | Decisão | Status |
|---|---|---|
| [0001](0001-monolito-modular.md) | Monólito modular em vez de microsserviços | Aceita |
| [0002](0002-react-fastapi.md) | React + FastAPI como stack | Aceita |
| [0003](0003-sqlite-dev-postgres-prod.md) | SQLite em desenvolvimento, Postgres em produção | Aceita |
| [0004](0004-multi-tenancy-teacher-id.md) | Multi-tenancy com coluna `teacher_id` | Aceita |
| [0005](0005-design-tokens-css.md) | Design tokens em CSS puro (custom properties) | Aceita |
| [0006](0006-diario-na-tabela-de-aulas.md) | Diário de aula em colunas da tabela de aulas, com horário local | Aceita |
| [0007](0007-mensagens-por-link-do-whatsapp.md) | Mensagens prontas por link do WhatsApp (`wa.me`), sem integração | Aceita |
| [0008](0008-identidade-roxo-mistico.md) | Identidade visual roxo místico: ametista, menu noite e dourado | Aceita |

## Modelo para novos ADRs

```markdown
# ADR-XXXX: Título

- **Status:** Proposta | Aceita | Substituída por ADR-YYYY
- **Data:** AAAA-MM-DD

## Contexto
Qual problema precisamos resolver?

## Opções consideradas
1. Opção A: prós / contras
2. Opção B: prós / contras

## Decisão
Escolhemos ... porque ...

## Consequências
O que fica mais fácil? O que fica mais difícil?
```
