# ADR-0004: Multi-tenancy com coluna `teacher_id`

- **Status:** Aceita
- **Data:** 2026-12-13

## Contexto

Em um SaaS, vários clientes (tenants) usam o mesmo sistema. No Aulora, cada professor é um tenant e **nunca** pode ver dados de outro.

## Opções consideradas

1. **Um banco por professor**: isolamento máximo, mas caro e complexo de manter.
2. **Um schema por professor** (Postgres): bom isolamento, mas migrações ficam complicadas.
3. **Banco e tabelas compartilhados, com coluna `teacher_id`**: simples e barato; o isolamento depende do código filtrar corretamente.

## Decisão

**Opção 3: coluna `teacher_id` em todas as tabelas de dados.**

Para reduzir o risco de esquecer o filtro:
- O `teacher_id` vem **sempre do token** do usuário logado, nunca do corpo da requisição.
- Uma função auxiliar única busca registros já filtrados pelo professor.
- Um teste automatizado garante que o professor A recebe `404` ao tentar acessar um aluno do professor B.

## Consequências

- ➕ Modelo mais comum em SaaS B2B pequenos e médios; fácil de explicar em entrevistas.
- ➖ Um bug de filtro vazaria dados: por isso os testes de isolamento são obrigatórios.
- 🔭 Evolução possível: Row Level Security do Postgres como segunda camada de proteção.
