# Diário do projeto (devlog)

Um registro curto por semana. Ele serve para três coisas: lembrar decisões, mostrar evolução no GitHub e virar matéria-prima para os posts do LinkedIn.

## Modelo

```markdown
## Semana N: título (AAAA-MM-DD)

**Entreguei:** ...
**Aprendi:** ...
**Travei em / como resolvi:** ...
**Decisão de produto:** ...
**Próxima semana:** ...
```

---

## Semana 1: fundação (2026-12-13 a 2026-12-14)

**Entreguei:**
- Docs de produto: visão, personas, PRD, métricas, arquitetura, 8 ADRs e roadmap.
- API de alunos com testes e a tela React que lista e cadastra alunos.
- [Protótipo clicável](../07-prototipo.md) com 7 telas e o design system.
- Revisão de UX, cores e acessibilidade (meta WCAG 2.2 AA).
- [A Nivela no dia a dia](../02-prd/prd-dia-a-dia.md): API de aulas, diário de aula, Meu dia e mensagens prontas para o WhatsApp.
- Nova identidade roxo místico e o [Painel do mês](../02-prd/prd-painel.md).
- Repositório publicado no GitHub, com CI rodando testes e build a cada envio.

**Aprendi:**
- Nome também se testa: "Aulora" lembrava a Alura e virou Nivela.
- Dashboard começa pela pergunta, não pelo gráfico. O Meu dia responde "o que eu faço hoje?"; o Painel do mês, "como vai o meu trabalho?".
- Com design tokens, troquei a cor da marca inteira mexendo em um arquivo só (`tokens.css`).
- Hora de aula tem armadilha: "14:00" é 14:00 no relógio da professora, então guardo a hora local, sem fuso ([ADR-0006](../04-arquitetura/adr/0006-diario-na-tabela-de-aulas.md)).

**Travei em / como resolvi:**
- Subi o projeto pelo botão de upload do site do GitHub e só foram 3 arquivos. O `ci.yml` ficou fora de `.github/workflows/` e o CI não rodava. Resolvi enviando com `git push`, depois de juntar as duas histórias com um merge.
- Uma versão nova do SQLModel passou a recusar datas sem fuso, e os testes de aulas quebraram. Resolvi com o tipo `NaiveDatetime` do Pydantic, que aceita só hora local e recusa as outras com erro 422 em vez de converter em silêncio.

**Decisões de produto:**
- Começar por alunos, porque é a base de todo o resto (aulas e pagamentos dependem de alunos).
- Focar no professor autônomo. Escolas com vários professores ficam como hipótese no backlog.
- O Painel não compara o mês em andamento com o anterior: um mês pela metade sempre perderia.

**Próxima semana:** editar e arquivar alunos (US-04).
