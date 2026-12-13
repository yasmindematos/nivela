# ADR-0002: React + FastAPI como stack

- **Status:** Aceita
- **Data:** 2026-12-13

## Contexto

Precisamos de uma stack que seja amigável para quem está começando, muito usada no mercado (bom para o portfólio) e adequada a um SaaS com API e interface web.

## Opções consideradas

1. **Next.js full-stack (TypeScript)**: uma linguagem só; mas mistura frontend e backend, o que esconde conceitos importantes para quem está aprendendo.
2. **React + FastAPI (Python)**: frontend e backend separados, comunicando via API REST.
3. **Django com templates**: muito produtivo, mas menos comum para SPAs modernas.

## Decisão

**React (com Vite e TypeScript) + FastAPI.**

- FastAPI gera **documentação interativa automática** em `/docs`: ótimo para aprender e para mostrar no portfólio.
- Python tem sintaxe acessível e é muito pedido em vagas, inclusive de dados.
- Separar frontend e backend deixa claro o contrato da API, conceito central em product engineering.

## Consequências

- ➕ Aprende duas linguagens muito usadas (Python e TypeScript).
- ➕ API pode servir um app mobile no futuro.
- ➖ Dois projetos para rodar em desenvolvimento e dois deploys.
- ➖ Precisa configurar CORS (permissão para o frontend chamar a API).
