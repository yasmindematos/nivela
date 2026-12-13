# Roadmap: 8 semanas

Cada semana tem **uma entrega de produto**, **um conceito técnico** para aprender e **um registro** para o diário do projeto (que depois vira post no LinkedIn).

Ritmo sugerido: 6 a 10 horas por semana.

| Semana | Entrega | Conceito que você aprende | Status |
|---|---|---|---|
| **1** | Documentação de produto + CRUD de alunos (API e tela) | REST, rotas, componentes React, `useState`/`useEffect` | ✅ base pronta |
| **2** | Editar/arquivar alunos, busca, validação de formulário | Métodos HTTP (PUT, DELETE), validação com Pydantic, testes com pytest | ⬜ |
| **3** | Cadastro e login de professor (US-01, US-02) | Hash de senha, JWT, rotas protegidas | ⬜ |
| **4** | Multi-tenancy + aulas e diário (E3, E6) | `teacher_id`, relacionamentos entre tabelas, teste de isolamento | 🟡 API de aulas e diário pronta; faltam `teacher_id` e a tela |
| **5** | Pagamentos e pendências (E4) | `Decimal` para dinheiro, consultas com filtros e agregação | ⬜ |
| **6** | Meu dia (E5) + polimento de UX | Endpoints de resumo, relógio injetável para testar datas, estados de carregando/erro/vazio | 🟡 endpoint `/my-day` pronto; falta a tela |
| **7** | Mensagens prontas (E7) + diário na ficha + eventos de métricas | Links do WhatsApp e codificação de URL, tracking de eventos | 🟡 API de mensagens pronta; faltam a tela e os eventos |

> **Revisão de 2026-12-13:** as semanas 4, 6 e 7 mudaram com [A Nivela no dia a dia](02-prd/prd-dia-a-dia.md). O dashboard virou **Meu dia**, os planos de aula viraram **diário de aula**, e entraram as **mensagens prontas**. O prazo continua de 8 semanas: a biblioteca de planos de aula foi para o backlog para abrir espaço.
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
- Saldo do pacote de aulas ("restam 2 de 8") com mensagem pronta de renovação
- Biblioteca de planos de aula reaproveitáveis, ligada ao diário
- **Hipótese: escolas pequenas (2 a 10 professores).** Hoje fora do escopo ([por quê](02-prd/prd-dia-a-dia.md#priorização-rice)). Antes de construir, validar com entrevistas se a dor da coordenação (ver a agenda e o diário de todos, substituir um professor que faltou) é forte o bastante. Exigiria: a escola como tenant no lugar do professor (revisão do [ADR-0004](04-arquitetura/adr/0004-multi-tenancy-teacher-id.md)), papéis de coordenação e professor, convites e agenda compartilhada. A escola de 20 professores continua sendo [anti-persona](01-discovery/personas.md#anti-persona-escola-de-idiomas-com-20-professores)
