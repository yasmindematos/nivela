# PRD: Nivela MVP

| | |
|---|---|
| **Status** | Em construção |
| **Responsável** | Yasmin de Matos (Product Engineer) |
| **Última atualização** | 2026-12-13 |
| **Prazo alvo** | 8 semanas |
| **Protótipo** | [Telas clicáveis do MVP](../07-prototipo.md) |
| **Complementos** | [A Nivela no dia a dia](prd-dia-a-dia.md): Meu dia, diário de aula e mensagens prontas · [Painel do mês](prd-painel.md) |

## 1. Contexto e problema

Professores autônomos de idiomas gastam horas por semana organizando alunos, agenda e cobranças em ferramentas desconectadas. Veja a [visão do produto](../00-visao-do-produto.md) e as [personas](../01-discovery/personas.md).

## 2. Objetivo do MVP

Provar que um professor com 5 a 30 alunos consegue **substituir a planilha** pela Nivela para gerenciar alunos, aulas e pagamentos.

**Critério de sucesso do MVP:** um professor de teste consegue, sem ajuda, cadastrar 5 alunos, registrar 1 semana de aulas e ver quem está com pagamento pendente em menos de 15 minutos.

## 3. Escopo

### Dentro (MVP)

| # | Épico | Prioridade |
|---|---|---|
| E1 | Cadastro e login do professor | Must |
| E2 | Gestão de alunos | Must |
| E3 | Registro de aulas (agenda simples) | Must |
| E4 | Controle de pagamentos | Must |
| E5 | Meu dia: próxima aula com contexto e pendências ([detalhes](prd-dia-a-dia.md#e5-meu-dia)) | Must |
| E6 | Diário de aula: fechar a aula e ver o histórico do aluno ([detalhes](prd-dia-a-dia.md#e6-diário-de-aula)) | Should |
| E7 | Mensagens prontas para o WhatsApp ([detalhes](prd-dia-a-dia.md#e7-mensagens-prontas)) | Should |
| E8 | Painel do mês: recebido, aulas, faltas, registro e alunos que pedem atenção ([detalhes](prd-painel.md)) | Should |

E5, E6 e E7 foram revistos em 2026-12-13 para a Nivela fazer parte do dia a dia da professora, e não só do administrativo da semana. O motivo e a priorização estão em [A Nivela no dia a dia](prd-dia-a-dia.md).

Priorização no método **MoSCoW**: Must (obrigatório), Should (importante), Could (desejável), Won't (fora agora).

### Fora (Won't, por enquanto)

- Pagamento real dentro do app (usaremos apenas registro manual; Stripe em modo de teste fica para a v2)
- Portal do aluno
- Integração com Google Agenda
- App mobile nativo
- Escolas com vários professores (hipótese no [backlog](../05-roadmap.md#backlog-v2-depois-do-mvp))

## 4. User stories e critérios de aceite

### E1: Autenticação

**US-01:** Como professor, quero criar uma conta com e-mail e senha, para acessar meus dados de qualquer lugar.
- [ ] Formulário com nome, e-mail e senha (mínimo 8 caracteres)
- [ ] E-mail duplicado mostra erro claro
- [ ] Senha é guardada com hash, nunca em texto puro

**US-02:** Como professor, quero fazer login e logout.
- [ ] Login devolve um token (JWT); rotas protegidas recusam acesso sem ele
- [ ] Um professor **nunca** vê dados de outro professor (isolamento por `teacher_id`)

### E2: Alunos

**US-03:** Como professor, quero cadastrar um aluno com nome, contato, idioma, nível e objetivo.
- [ ] Nome é obrigatório; o resto é opcional
- [ ] Nível segue o padrão CEFR (A1 a C2)

**US-04:** Como professor, quero ver, editar e arquivar alunos.
- [ ] Lista com busca por nome
- [ ] Arquivar esconde o aluno da lista, mas mantém o histórico

### E3: Aulas

**US-05:** Como professor, quero registrar uma aula (data, hora, aluno, duração).
**US-06:** Como professor, quero marcar a aula como *realizada*, *falta* ou *remarcada*.
- [ ] Status padrão: *agendada*
- [ ] Ver aulas da semana atual em lista

### E4: Pagamentos

**US-07:** Como professor, quero registrar um pagamento recebido de um aluno (valor, data, referência).
**US-08:** Como professor, quero ver quais alunos estão com pagamento pendente no mês.
- [ ] Pendente = aluno ativo sem pagamento registrado no mês corrente

### E5: Meu dia

**US-09:** Como professor, quero ver ao entrar: aulas de hoje, total recebido no mês e alunos pendentes.

Ampliada pelas US-11 (próxima aula com contexto) e US-12 (pendências do dia), em [A Nivela no dia a dia](prd-dia-a-dia.md#e5-meu-dia).

### E6: Diário de aula

~~**US-10:** Como professor, quero anotar o conteúdo dado em cada aula, para consultar o histórico do aluno.~~ Substituída pelas US-13 (fechar a aula em um só lugar) e US-14 (diário do aluno), em [A Nivela no dia a dia](prd-dia-a-dia.md#e6-diário-de-aula).

### E7: Mensagens prontas

US-15 (lembrete de aula), US-16 (resumo da aula) e US-17 (lembrete de pagamento), em [A Nivela no dia a dia](prd-dia-a-dia.md#e7-mensagens-prontas).

### E8: Painel do mês

US-18 (o mês de relance), US-19 (comparar meses), US-20 (aulas por semana e receita dos últimos 6 meses) e US-21 (alunos que pedem atenção), em [Painel do mês](prd-painel.md#5-user-stories). O painel inicial pensado no começo do projeto virou o **Meu dia** (E5); este é outro painel, para o fim da semana e do mês.

## 5. Requisitos não funcionais

| Requisito | Meta |
|---|---|
| Segurança | Senhas com hash (bcrypt); isolamento de dados por professor; HTTPS em produção |
| Desempenho | Páginas principais respondem em < 500 ms com 100 alunos |
| Acessibilidade | WCAG 2.2 nível AA: contraste, teclado, leitor de tela e alvos de 44 px ([checklist](../08-design/acessibilidade.md)) |
| Privacidade (LGPD) | Professor pode exportar e excluir seus dados |
| Qualidade | Testes automatizados no backend rodando no CI a cada push |

## 6. Métricas

Ver [métricas](../03-metricas.md).

## 7. Riscos e perguntas em aberto

| Risco / pergunta | Como mitigar |
|---|---|
| Professores preferem a planilha por hábito | Importação de CSV na v2; onboarding com dados de exemplo |
| Modelos de cobrança variam (avulsa, pacote, mensal) | MVP suporta só registro manual de pagamento; aprender antes de automatizar |
| Escopo cresce demais para uma pessoa | Roadmap semanal com escopo fixo; o que não couber vai para o backlog |
