# Arquitetura

## Visão geral

```mermaid
flowchart LR
    U[Professor no navegador] --> F[Frontend React<br/>Vite + TypeScript]
    F -- HTTP/JSON --> B[Backend FastAPI<br/>Python]
    B -- SQLModel --> D[(Banco de dados<br/>SQLite em dev<br/>Postgres em produção)]
```

Uma arquitetura simples de **três camadas**: interface, API e banco. Para um MVP com uma pessoa desenvolvendo, isso é o suficiente; microsserviços seriam complexidade sem benefício (ver [ADR-0001](adr/0001-monolito-modular.md)).

## Componentes

| Componente | Tecnologia | Papel |
|---|---|---|
| Frontend | React + TypeScript + Vite | Telas, formulários, chamadas à API |
| Backend | FastAPI (Python) | Regras de negócio, autenticação, validação |
| ORM | SQLModel | Mapeia classes Python para tabelas |
| Banco | SQLite (dev) → Postgres (prod) | Persistência ([ADR-0003](adr/0003-sqlite-dev-postgres-prod.md)) |
| Testes | pytest | Testes automatizados da API |
| CI | GitHub Actions | Roda os testes a cada push |
| Deploy (semana 8) | Render ou Railway (backend) + Vercel ou Netlify (frontend) | Hospedagem com plano gratuito |

## Estrutura de pastas do backend

```
backend/
├── app/
│   ├── main.py          # cria o app FastAPI e registra as rotas
│   ├── database.py      # conexão com o banco
│   ├── clock.py         # o "agora" da API, trocado por uma data fixa nos testes
│   ├── models.py        # tabelas e esquemas (SQLModel)
│   ├── queries.py       # consultas de aulas usadas por mais de uma rota
│   ├── messages.py      # mensagens prontas e link do WhatsApp (funções puras)
│   └── routers/
│       ├── students.py  # rotas /students e /students/{id}/diary
│       ├── lessons.py   # rotas /lessons: agendar, fechar, reabrir, mensagem
│       ├── my_day.py    # rota /my-day
│       └── dashboard.py # rota /dashboard (Painel do mês)
└── tests/
    ├── conftest.py      # banco em memória, relógio parado e atalhos
    ├── test_students.py
    ├── test_lessons.py
    ├── test_my_day.py
    ├── test_dashboard.py
    └── test_messages.py
```

Cada **router** agrupa as rotas de um recurso (alunos, aulas, pagamentos). Conforme o projeto crescer, a lógica de negócio sai dos routers para uma pasta `services/`.

## Multi-tenancy (vários professores, dados separados)

Todo SaaS precisa garantir que um cliente não veja os dados de outro. Estratégia escolhida: **banco compartilhado, coluna `teacher_id` em todas as tabelas** ([ADR-0004](adr/0004-multi-tenancy-teacher-id.md)).

Regra de ouro no código: **toda consulta filtra por `teacher_id` do usuário logado.** Isso será testado com um teste específico: "professor A não consegue ler aluno do professor B".

## Fluxo de autenticação (semana 3)

```mermaid
sequenceDiagram
    participant P as Professor
    participant F as Frontend
    participant B as Backend
    P->>F: e-mail + senha
    F->>B: POST /auth/login
    B->>B: confere hash da senha
    B-->>F: token JWT
    F->>B: GET /students (Authorization: Bearer token)
    B->>B: lê teacher_id do token
    B-->>F: só os alunos desse professor
```

## Segurança (checklist)

- [ ] Senhas com bcrypt
- [ ] JWT com expiração
- [ ] CORS liberado apenas para o domínio do frontend
- [ ] Segredos em variáveis de ambiente (`.env`), nunca no Git
- [ ] Validação de entrada com Pydantic (FastAPI faz isso por padrão)
