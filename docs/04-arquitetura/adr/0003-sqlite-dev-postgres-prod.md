# ADR-0003: SQLite em desenvolvimento, Postgres em produção

- **Status:** Aceita
- **Data:** 2026-12-13

## Contexto

Queremos começar a programar sem instalar e configurar um servidor de banco de dados, mas o produto em produção precisa de um banco robusto.

## Opções consideradas

1. **Postgres desde o início (via Docker)**: igual à produção, mas exige aprender Docker logo na semana 1.
2. **SQLite em dev, Postgres em produção**: zero configuração local; o SQLModel/SQLAlchemy abstrai as diferenças.
3. **SQLite sempre**: simples, mas não lida bem com vários acessos simultâneos em produção.

## Decisão

**SQLite em desenvolvimento e testes; Postgres em produção.** A URL do banco vem da variável de ambiente `DATABASE_URL`, com SQLite como padrão.

## Consequências

- ➕ `uvicorn app.main:app` funciona logo após instalar as dependências.
- ➕ Testes rodam com banco em memória, rápidos e isolados.
- ➖ Pequenas diferenças entre os bancos podem aparecer; mitigação: rodar os testes contra Postgres no CI a partir da semana 8.
