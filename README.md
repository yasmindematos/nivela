# Nivela

> **Cada aluno, um nível acima.** O back-office do professor autônomo de idiomas: alunos, aulas, planos e pagamentos em um só lugar, com a evolução de cada aluno à vista.

![CI](https://github.com/yasmindematos/nivela/actions/workflows/ci.yml/badge.svg)

> ⚠️ **Projeto fictício de portfólio.** Nivela não é uma empresa real. Este repositório documenta um projeto de **Product Engineering de ponta a ponta**: da descoberta do problema ao deploy.

## Por que este projeto existe

Professores autônomos de idiomas gerenciam alunos, agenda e cobranças com planilhas, Google Agenda e WhatsApp, e perdem horas por semana com isso. A Nivela explora como um SaaS simples resolveria essa dor, e serve para eu praticar todas as etapas de construção de um produto.

## O que tem aqui

| Etapa | Documento |
|---|---|
| 🎯 Visão e proposta de valor | [docs/00-visao-do-produto.md](docs/00-visao-do-produto.md) |
| 🔍 Descoberta | [Personas](docs/01-discovery/personas.md) · [Alternativas](docs/01-discovery/concorrentes.md) · [Roteiro de entrevista](docs/01-discovery/roteiro-entrevista.md) |
| 📋 Definição | [PRD do MVP](docs/02-prd/prd-mvp.md) · [A Nivela no dia a dia](docs/02-prd/prd-dia-a-dia.md) · [Painel do mês](docs/02-prd/prd-painel.md) |
| 🧪 Protótipo | [Protótipo clicável das 6 telas do MVP](docs/07-prototipo.md) |
| 🎨 Design | [UX, cores, design system e acessibilidade (WCAG 2.2 AA)](docs/08-design/README.md) |
| 📈 Métricas | [North Star, funil e eventos](docs/03-metricas.md) |
| 🏗️ Arquitetura | [Visão geral](docs/04-arquitetura/arquitetura.md) · [Modelo de dados](docs/04-arquitetura/modelo-de-dados.md) · [ADRs](docs/04-arquitetura/adr/README.md) |
| 🗺️ Roadmap | [8 semanas](docs/05-roadmap.md) |
| 📓 Diário | [Devlog semanal](docs/diario/README.md) |

## Stack

- **Frontend:** React + TypeScript + Vite
- **Backend:** Python + FastAPI + SQLModel
- **Banco:** SQLite (dev) → Postgres (produção)
- **Qualidade:** pytest + GitHub Actions

Por que essa stack? Veja o [ADR-0002](docs/04-arquitetura/adr/0002-react-fastapi.md).

## Como rodar localmente

Pré-requisitos: Python 3.12+ e Node.js 20+.

### 1. Backend (terminal 1)

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate          # Windows
# source .venv/bin/activate     # macOS/Linux
pip install -r requirements.txt
fastapi dev app/main.py
```

API em http://localhost:8000 · documentação interativa em **http://localhost:8000/docs**

### 2. Frontend (terminal 2)

```bash
cd frontend
npm install
npm run dev
```

App em http://localhost:5173

### 3. Testes

```bash
cd backend
pytest
```

## Status

| Funcionalidade | Status |
|---|---|
| Cadastro e listagem de alunos | ✅ |
| Editar e arquivar alunos | 🚧 semana 2 |
| Login de professor | ⬜ semana 3 |
| Aulas e diário de aula | 🟡 API pronta, tela na semana 4 |
| Pagamentos | ⬜ semana 5 |
| Meu dia | 🟡 API pronta, tela na semana 6 |
| Painel do mês | 🟡 API de aulas e alunos pronta; receita e tela na semana 6 |
| Mensagens prontas (WhatsApp) | 🟡 API pronta, tela na semana 7 |
| Deploy | ⬜ semana 8 |

## Autora

**Yasmin de Matos** · Product Engineer em formação
[LinkedIn](https://www.linkedin.com/in/yasmindematos/) · [GitHub](https://github.com/yasmindematos)
