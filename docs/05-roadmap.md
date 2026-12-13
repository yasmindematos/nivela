# Roadmap: 8 semanas

Cada semana tem **uma entrega de produto**, **um conceito técnico** para aprender e **um registro** para o diário do projeto (que depois vira post no LinkedIn).

Ritmo sugerido: 6 a 10 horas por semana.

| Semana | Entrega | Conceito que você aprende | Status |
|---|---|---|---|
| **1** | Documentação de produto + CRUD de alunos (API e tela) | REST, rotas, componentes React, `useState`/`useEffect` | ✅ base pronta |
| **2** | Editar/arquivar alunos, busca, validação de formulário | Métodos HTTP (PUT, DELETE), validação com Pydantic, testes com pytest | ⬜ |
| **3** | Cadastro e login de professor (US-01, US-02) | Hash de senha, JWT, rotas protegidas | ⬜ |
| **4** | Multi-tenancy + aulas (E3) | `teacher_id`, relacionamentos entre tabelas, teste de isolamento | ⬜ |
| **5** | Pagamentos e pendências (E4) | `Decimal` para dinheiro, consultas com filtros e agregação | ⬜ |
| **6** | Dashboard (E5) + polimento de UX | Endpoints de resumo, estados de carregando/erro/vazio, acessibilidade | ⬜ |
| **7** | Planos de aula (E6) + eventos de métricas | Tracking de eventos, analytics de produto | ⬜ |
| **8** | Deploy + Postgres + case final | Variáveis de ambiente, deploy, CI completo | ⬜ |

## Como trabalhar cada semana

1. **Segunda:** releia a user story no [PRD](02-prd/prd-mvp.md) e abra a tela correspondente no [protótipo](07-prototipo.md). Crie uma *issue* no GitHub para ela.
2. **Durante a semana:** crie uma *branch* (`feat/nome-da-feature`), programe em pequenos commits.
3. **Teste:** escreva pelo menos um teste por endpoint novo.
4. **Sexta:** abra um *Pull Request* para você mesma, revise e faça o merge.
5. **Registre:** escreva 5 linhas no [diário](diario/README.md): o que fez, o que aprendeu, o que travou.

## Backlog (v2, depois do MVP)

- Evolução do aluno: histórico de mudanças de nível (A1 → C2) e relatório de progresso para compartilhar com o aluno
- Pagamento online com Stripe em modo de teste
- Portal do aluno (ver próximas aulas e pagamentos)
- Lembretes automáticos de cobrança por e-mail
- Importar alunos de planilha CSV
- Integração com Google Agenda
- Plano Free vs. Pro (limite de 5 alunos)
