# Nivela

> **Cada aluno, um nível acima.** O back-office do professor autônomo de idiomas: alunos, aulas, diário de aula e pagamentos em um só lugar, com a evolução de cada aluno à vista.

[![CI](https://github.com/yasmindematos/nivela/actions/workflows/ci.yml/badge.svg)](https://github.com/yasmindematos/nivela/actions/workflows/ci.yml)

> ⚠️ **Projeto fictício de portfólio.** Nivela não é uma empresa real. Este repositório documenta um projeto de **Product Engineering de ponta a ponta**: da descoberta do problema ao deploy.

![Tela Meu dia: a próxima aula com o que a professora e a aluna trabalharam da última vez, a agenda de hoje com o status de cada aula e as pendências de aulas e pagamentos](docs/img/prototipo-meu-dia.png)

<sub>Tela **Meu dia** no protótipo navegável. Todos os nomes e dados são de exemplo.</sub>

## Por que este projeto existe

Professores autônomos de idiomas gerenciam alunos, agenda e cobranças com planilhas, Google Agenda e WhatsApp, e perdem horas por semana com isso. A Nivela explora como um SaaS simples resolveria essa dor, e serve para eu praticar todas as etapas de construção de um produto.

## Como a Nivela funciona

A professora abre a Nivela para três coisas: saber o que tem hoje, registrar a aula em segundos e falar com o aluno pelo WhatsApp. No fim do mês, ela vê como vai o trabalho.

<table>
  <tr>
    <td width="50%"><b>Painel do mês</b><br>Quem pede atenção hoje e o mês em números: recebido, aulas, faltas e registro.</td>
    <td width="50%"><b>Ficha e diário do aluno</b><br>Cada aula com o que foi trabalhado, o dever e uma nota que só a professora vê.</td>
  </tr>
  <tr>
    <td><img src="docs/img/prototipo-painel-do-mes.png" alt="Painel do mês com alunos que pedem atenção, alunos por nível, valor recebido, taxa de faltas e gráficos de aulas por semana e de recebimento em 6 meses"></td>
    <td><img src="docs/img/prototipo-ficha-do-aluno.png" alt="Ficha da aluna Ana Souza com dados, pagamentos e o diário de aulas em linha do tempo"></td>
  </tr>
  <tr>
    <td><b>Aulas da semana</b><br>A agenda por dia, com o status de cada aula.</td>
    <td><b>Pagamentos</b><br>Quem já pagou, quem está pendente e o total do mês.</td>
  </tr>
  <tr>
    <td><img src="docs/img/prototipo-aulas-da-semana.png" alt="Aulas da semana organizadas por dia, cada uma com horário, aluno e status"></td>
    <td><img src="docs/img/prototipo-pagamentos.png" alt="Pagamentos de dezembro com o total recebido, os 3 alunos pendentes e a lista de pagamentos recebidos"></td>
  </tr>
</table>

As telas, as decisões de design e o roteiro de teste com professores estão em [Protótipo](docs/07-prototipo.md).

## O que tem aqui

| Etapa | Documento |
|---|---|
| 🎯 Visão e proposta de valor | [docs/00-visao-do-produto.md](docs/00-visao-do-produto.md) |
| 🔍 Descoberta | [Personas](docs/01-discovery/personas.md) · [Alternativas](docs/01-discovery/concorrentes.md) · [Roteiro de entrevista](docs/01-discovery/roteiro-entrevista.md) |
| 📋 Definição | [PRD do MVP](docs/02-prd/prd-mvp.md) · [A Nivela no dia a dia](docs/02-prd/prd-dia-a-dia.md) · [Painel do mês](docs/02-prd/prd-painel.md) |
| 🧪 Protótipo | [Protótipo navegável com 7 telas e o design system](docs/07-prototipo.md) |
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

### O app hoje

O código é construído uma semana por vez. Por enquanto, a tela de alunos já funciona de ponta a ponta, e a API tem as rotas de aulas, Meu dia e Painel, todas documentadas e testadas.

<table>
  <tr>
    <td width="50%"><b>Cadastro e lista de alunos</b> (React + FastAPI)</td>
    <td width="50%"><b>Documentação interativa da API</b> (em <code>/docs</code>)</td>
  </tr>
  <tr>
    <td><img src="docs/img/app-alunos.png" alt="App real: formulário de novo aluno e a lista com 6 alunos, idioma e nível"></td>
    <td><img src="docs/img/api-documentacao.png" alt="Documentação da API com as rotas de alunos, aulas, Meu dia e Painel"></td>
  </tr>
</table>

## Autora

**Yasmin de Matos** · Product Engineer em formação
[LinkedIn](https://www.linkedin.com/in/yasmindematos/) · [GitHub](https://github.com/yasmindematos)
