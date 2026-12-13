# PRD: a Nivela no dia a dia do professor

| | |
|---|---|
| **Status** | Aprovado para o MVP |
| **Data** | 2026-12-13 |
| **Complementa** | [PRD do MVP](prd-mvp.md): substitui o épico E5 (dashboard), amplia o E6 (planos de aula) e cria o E7 (mensagens prontas) |
| **Protótipo** | [Meu dia, Fechar aula e Diário do aluno](../07-prototipo.md#versão-3-o-dia-a-dia-do-professor) |
| **Decisões técnicas** | [ADR-0006](../04-arquitetura/adr/0006-diario-na-tabela-de-aulas.md) e [ADR-0007](../04-arquitetura/adr/0007-mensagens-por-link-do-whatsapp.md) |

## Resumo

O MVP original resolve o **administrativo**: cadastrar alunos, registrar aulas e pagamentos. São tarefas semanais ou mensais. Uma ferramenta que a professora abre uma vez por semana perde para o WhatsApp e para a memória.

Esta revisão leva a Nivela para dentro do **ciclo de cada aula**: antes (lembrar onde parou), depois (registrar o que aconteceu) e entre as aulas (falar com o aluno). Assim a professora abre a Nivela **várias vezes por dia**, e cada abertura deixa um registro que vira o histórico e a evolução do aluno.

## 1. Problema

A professora autônoma vive o dia em blocos: aula, 5 a 15 minutos livres, outra aula. Hoje, nesses intervalos:

| Momento | O que ela faz hoje | O que dá errado |
|---|---|---|
| **Antes da aula** | Procura no caderno ou na conversa do WhatsApp o que fizeram da última vez | Começa a aula perdida, repete conteúdo, esquece o dever que passou |
| **Depois da aula** | Confia na memória ou anota num papel | Na sexta já não lembra o que deu na segunda; a aula não fica registrada |
| **Entre as aulas** | Digita o mesmo lembrete e o mesmo resumo de novo, aluno por aluno | Tempo perdido; mensagens esquecidas; aluno falta sem aviso |

O MVP original só ajudava no "depois", e de forma incompleta (marcar o status numa tela e anotar o conteúdo em outra; ver a [revisão de UX](../08-design/ux.md#fechar-uma-aula)).

> Os dados acima são hipóteses do projeto fictício. Num produto real, eles viriam das [entrevistas](../01-discovery/roteiro-entrevista.md) e seriam confirmados no teste de usabilidade (seção 8).

## 2. O ciclo da aula

```mermaid
flowchart LR
    A["Antes<br/>Onde paramos?"] --> B["Aula<br/>(Meet, Zoom ou presencial)"]
    B --> C["Depois<br/>Fechar a aula"]
    C --> D["Entre aulas<br/>Resumo e lembretes"]
    D --> A
    C -. "o registro de hoje é<br/>o contexto da próxima" .-> A
```

A seta pontilhada é a ideia central: **o registro feito depois de uma aula é exatamente o contexto de que ela precisa antes da próxima**. Quanto mais a professora registra, mais útil a Nivela fica, e mais difícil é voltar para o caderno.

## 3. Jobs to be done

O formato *Job to be done* descreve a situação, a motivação e o resultado esperado, sem falar de tela:

1. **Quando** vou começar uma aula, **quero** lembrar em 10 segundos onde paramos e qual foi o dever, **para** não começar perdida na frente do aluno.
2. **Quando** termino uma aula, **quero** registrar o que aconteceu antes da próxima começar, **para** não depender da memória.
3. **Quando** preciso falar com o aluno (lembrete, resumo, dever), **quero** uma mensagem pronta no WhatsApp, **para** não escrever a mesma coisa toda vez.
4. **Quando** o aluno pergunta "estou evoluindo?", **quero** mostrar o histórico das aulas, **para** ele enxergar o progresso e renovar o pacote.

## 4. Oportunidades e soluções

Na **árvore de oportunidades** (método de Teresa Torres), o resultado que queremos fica no topo, as oportunidades (dores) no meio e as soluções embaixo. Ela evita pular direto para a solução.

```mermaid
flowchart TD
    R["Resultado: a professora usa a Nivela<br/>3 ou mais dias por semana"]
    R --> O1["Não lembra onde parou"]
    R --> O2["Registrar a aula dá trabalho"]
    R --> O3["Mensagens repetidas"]
    R --> O4["Esquece o que ficou pendente"]
    O1 --> S1["Próxima aula com o contexto da última"]
    O1 --> S5["Diário do aluno"]
    O2 --> S2["Fechar aula em 30 segundos"]
    O3 --> S3["Mensagens prontas no WhatsApp"]
    O4 --> S4["Pendências do dia"]
```

### Priorização (RICE)

RICE = **R**each (alcance) × **I**mpacto × **C**onfiança ÷ **E**sforço. Os números são estimativas para 100 professores ativos por mês:

| Iniciativa | Alcance | Impacto (0,25 a 3) | Confiança | Esforço (semanas) | RICE |
|---|---|---|---|---|---|
| Fechar aula em 30 segundos | 100 | 3 | 80% | 1 | **240** |
| Pendências do dia | 100 | 1 | 80% | 0,5 | **160** |
| Próxima aula com contexto | 100 | 2 | 70% | 1 | **140** |
| Mensagens prontas no WhatsApp | 80 | 2 | 60% | 1 | **96** |
| Diário do aluno | 60 | 2 | 70% | 1 | **84** |
| Saldo do pacote de aulas | 50 | 2 | 50% | 2 | 25 |
| Escolas com vários professores | 10 | 3 | 30% | 6 | 1,5 |

As cinco primeiras entram no MVP. O saldo do pacote e as escolas vão para o [backlog](../05-roadmap.md#backlog-v2-depois-do-mvp).

**Por que escolas ficam de fora (decisão de 2026-12-13).** O público principal é a professora autônoma, então uma escola alcança poucos usuários agora. Atender escolas também exige muito esforço: papéis (coordenação e professor), convites, agenda compartilhada e uma revisão do [ADR-0004](../04-arquitetura/adr/0004-multi-tenancy-teacher-id.md) para o tenant deixar de ser o professor e passar a ser a escola. A ideia está registrada no backlog como hipótese para depois do MVP.

## 5. Escopo e user stories

| # | Épico | Prioridade | Antes |
|---|---|---|---|
| E5 | **Meu dia** (tela inicial) | Must | Era "Painel inicial (dashboard)", Should |
| E6 | **Diário de aula** | Should | Era "Planos de aula", Could |
| E7 | **Mensagens prontas** | Should | Novo |

### E5: Meu dia

**US-11:** Como professora, quero ver ao abrir a Nivela a minha próxima aula com o que fizemos na última, para começar sabendo onde paramos.
- [ ] O cartão "Próxima aula" mostra aluno, horário, nível e duração; durante a aula, ele diz "Agora"
- [ ] "Onde vocês pararam" traz o conteúdo e o dever da última aula realizada desse aluno, com a data
- [ ] A nota privada aparece com a marca "Só você vê"
- [ ] Sem aulas hoje: uma frase e o atalho para a semana

**US-12:** Como professora, quero ver as pendências do dia, para não esquecer nada.
- [ ] "Para fechar": aulas que já terminaram e continuam *agendadas*, inclusive de dias anteriores
- [ ] Pagamentos pendentes do mês, com atalho para Pagamentos
- [ ] O resumo do mês (US-09) continua, em uma linha

### E6: Diário de aula

**US-13:** Como professora, quero fechar uma aula em um só lugar (status, o que trabalhamos, dever e uma nota só minha), em até 30 segundos.
- [ ] Status obrigatório: *realizada*, *falta* ou *remarcada* (*agendada* não fecha a aula)
- [ ] Conteúdo, dever e nota privada são opcionais; texto só com espaços conta como vazio
- [ ] O momento do fechamento fica registrado
- [ ] Logo depois de salvar, o aviso oferece **Desfazer** e **Enviar resumo**

**US-14:** Como professora, quero ver o diário de cada aluno, para preparar a próxima aula e mostrar a evolução.
- [ ] Linha do tempo das aulas fechadas, da mais recente para a mais antiga
- [ ] Faltas e remarcações aparecem, para o histórico ficar completo

Esta história substitui a US-10 ("anotar o conteúdo dado em cada aula").

### E7: Mensagens prontas

**US-15:** Como professora, quero um lembrete de aula pronto para enviar no WhatsApp.
- [ ] O texto usa o primeiro nome do aluno e diz "hoje", "amanhã" ou a data, com o horário
- [ ] O botão abre o WhatsApp com o texto preenchido; ela revisa e envia do próprio número
- [ ] Sem telefone no cadastro, ela pode copiar o texto

**US-16:** Como professora, quero enviar ao aluno o resumo da aula (o que trabalhamos e o dever).
- [ ] A nota privada **nunca** entra na mensagem (há um teste automatizado para isso)
- [ ] Só disponível se a aula tiver conteúdo ou dever registrado

**US-17 (Could, semana 5):** lembrete de pagamento cordial para alunos pendentes, no mesmo formato.

## 6. Fora do escopo

- **Escolas com vários professores:** veja a decisão na seção 4.
- **Envio automático pelo WhatsApp:** a professora sempre revisa e envia ([ADR-0007](../04-arquitetura/adr/0007-mensagens-por-link-do-whatsapp.md)).
- **Saldo do pacote de aulas** ("restam 2 de 8"): backlog.
- **Biblioteca de planos de aula reaproveitáveis:** backlog. O diário já cobre a necessidade de consultar o que foi dado.

## 7. Métricas

A **North Star** evolui de "aulas registradas" para **aulas fechadas com registro por semana, por professor ativo**. Fechar com conteúdo ou dever mostra que a Nivela entrou no ciclo da aula, e não só na agenda. Detalhes em [métricas](../03-metricas.md).

| Tipo | Métrica | Meta hipotética |
|---|---|---|
| Hábito | Dias ativos por semana, por professor | 3 ou mais |
| Entrada | % de aulas fechadas no mesmo dia | 70% |
| Entrada | Tempo mediano para fechar uma aula | até 30 s |
| Valor para o aluno | % de aulas realizadas com resumo enviado | 30% |
| Guarda-corpo | Taxa de **Desfazer** logo após fechar | abaixo de 5% (acima disso, o fluxo está induzindo erro) |

## 8. Como validar

Teste de usabilidade com o [protótipo](../07-prototipo.md), sem ajuda:

1. "Você vai começar a próxima aula. Com quem é e qual dever você passou?" Meta: responder em até 10 segundos.
2. "A aula da Gabriela acabou. Registre que vocês viram *present perfect* e passe o exercício 3 da unidade 5." Meta: até 30 segundos.
3. "Mande o resumo dessa aula para ela." Observe se a pessoa confia que a nota privada não vai junto.

## 9. Riscos

| Risco | Mitigação |
|---|---|
| Fechar a aula vira burocracia | Só o status é obrigatório; **Marcar realizada** continua com um toque |
| Notas sobre alunos (às vezes menores de idade) são dados pessoais | A nota privada nunca sai do app; entra na exportação e na exclusão de dados (LGPD); a interface sugere não anotar dados de saúde |
| Horário sem fuso | Suficiente para quem trabalha num fuso só; registrado como limitação no [ADR-0006](../04-arquitetura/adr/0006-diario-na-tabela-de-aulas.md) |
| O link do WhatsApp abre o app errado no computador | O link `wa.me` abre o WhatsApp Web; sempre existe a opção de copiar o texto |

## 10. Onde está no código

A API do diário já existe, ainda sem login e sem `teacher_id` (que chegam nas semanas 3 e 4):

| Endpoint | História |
|---|---|
| `POST /lessons` e `GET /lessons?start=AAAA-MM-DD&days=7` | US-05 |
| `PATCH /lessons/{id}/close` e `PATCH /lessons/{id}/reopen` (o **Desfazer**) | US-13 (e US-06) |
| `GET /students/{id}/diary` | US-14 |
| `GET /my-day` | US-11 e US-12 |
| `GET /lessons/{id}/message?kind=reminder` ou `kind=summary` | US-15 e US-16 |
