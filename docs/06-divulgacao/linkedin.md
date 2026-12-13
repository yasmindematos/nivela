# Plano de divulgação: GitHub e LinkedIn

## GitHub: checklist antes de deixar o repositório público

- [ ] README com: o que é, print da tela, como rodar, links para os docs
- [ ] Aviso claro de que é um produto fictício para portfólio
- [ ] Badge do CI passando (verde)
- [ ] Repositório **fixado** no seu perfil do GitHub
- [ ] Descrição e *topics* no repositório: `saas`, `fastapi`, `react`, `product-engineering`, `edtech`
- [ ] Issues e Pull Requests organizados (recrutadores olham o histórico!)
- [ ] Nenhum segredo commitado (`.env` está no `.gitignore`)

## LinkedIn: série de posts (construindo em público)

Postar durante o projeto rende mais do que um post só no final. Sugestão: **4 posts** ao longo das 8 semanas.

### Post 1 (semana 1): o problema

> Estou começando um projeto de Product Engineering de ponta a ponta: um SaaS fictício para professores autônomos de idiomas.
>
> Antes de escrever código, escrevi o problema. Professores com 10, 20 alunos gerenciam tudo com planilha, agenda e WhatsApp, e perdem horas por semana com isso.
>
> Nesta semana defini: personas, PRD do MVP, North Star Metric e as primeiras decisões de arquitetura (ADRs).
>
> A próxima etapa é construir. Vou compartilhando o caminho por aqui. 🧵
>
> #ProductEngineering #SaaS #Python #React

*Imagem sugerida:* print da tabela de dores da visão do produto, ou do diagrama de arquitetura.

### Post 2 (semana 3 ou 4): uma decisão técnica

Tema: **multi-tenancy**, ou seja, como garantir que um professor nunca veja os dados de outro. Explique as 3 opções do [ADR-0004](../04-arquitetura/adr/0004-multi-tenancy-teacher-id.md) e por que escolheu a sua. Posts que mostram *raciocínio* geram mais conversa do que posts que mostram só resultado.

### Post 3 (semana 6): um aprendizado ou erro

Algo que deu errado e como você resolveu. Vulnerabilidade gera conexão. Use o [diário](../diario/README.md) como fonte.

### Post 4 (semana 8): o case completo

Estrutura sugerida:
1. **Gancho:** "Em 8 semanas, saí de uma folha em branco para um SaaS no ar."
2. **Problema** (2 linhas)
3. **O que construí** (3 bullets com features)
4. **Decisões de produto** (1 ou 2 com o porquê)
5. **Decisões técnicas** (1 ou 2)
6. **O que aprendi**
7. **Links:** GitHub + demo + vídeo curto (Loom) de 1 minuto

## Seção "Projetos" do perfil

Adicione o Aulora em **Perfil → Adicionar seção → Projetos**, com o link do GitHub e as competências: Product Management, Python, FastAPI, React, TypeScript, REST APIs.
