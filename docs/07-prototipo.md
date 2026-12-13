# Protótipo do MVP

> **[Abrir o protótipo clicável](https://claude.ai/artifact/CvrD1XiSCCSvRdUfAQmGPP)**: abra a tela **1 · Entrar** em *Play* e clique em **Entrar**. O menu lateral leva às outras telas.

## Por que prototipar antes de programar

O código da Nivela é construído uma semana por vez ([roadmap](05-roadmap.md)). Sem um protótipo, cada tela seria desenhada só na semana em que fosse programada, e problemas de fluxo apareceriam tarde, quando mudar custa mais.

O protótipo serve para três coisas:

1. **Validar o fluxo inteiro agora.** Dá para percorrer o critério de sucesso do [PRD](02-prd/prd-mvp.md) (cadastrar alunos, registrar a semana de aulas, ver quem está pendente) antes de existir backend para isso.
2. **Testar com professores.** É um roteiro pronto para o teste de usabilidade descrito abaixo.
3. **Guiar a construção.** Cada semana do roadmap tem uma tela de referência.

## As telas

| Tela | O que dá para fazer no protótipo | User stories | Semana do roadmap |
|---|---|---|---|
| 1 · Entrar | Alternar entre entrar e criar conta | US-01, US-02 | 3 |
| 2 · Painel | Ver as aulas de hoje, o total recebido no mês e os alunos pendentes | US-09 | 6 |
| 3 · Alunos | Buscar por nome (com ou sem acento), cadastrar, arquivar e reativar, mostrar arquivados | US-03, US-04 | 1 e 2 |
| 4 · Ficha do aluno | Ver dados, pagamentos e histórico de aulas; anotar o conteúdo da próxima aula | US-10 | 7 |
| 5 · Aulas da semana | Mudar o status de cada aula e registrar uma aula nova | US-05, US-06 | 4 |
| 6 · Pagamentos | Registrar o pagamento de um aluno pendente e ver o total recalculado | US-07, US-08 | 5 |

## Decisões de design

- **Mesma identidade do app.** O protótipo usa as cores que já estão no frontend (`frontend/src/index.css`): roxo `#4b3fd1` como cor principal, fundo `#f7f6f3`, texto `#1f1d2b`.
- **Status nunca só por cor.** Cada status de aula tem cor e texto: *Agendada* (roxo), *Realizada* (verde), *Falta* (vermelho), *Remarcada* (laranja). Quem não distingue cores ainda lê o status.
- **Pendência como o PRD define.** Pendente é o aluno ativo sem pagamento registrado no mês. A tela mostra essa regra por escrito, abaixo do título.
- **Sugestão de valor.** Ao registrar um pagamento, o valor vem preenchido com o do último pagamento do aluno. Assim a professora não digita o mesmo número todo mês, sem que a Nivela precise de um campo de mensalidade (os modelos de cobrança variam; ver riscos no PRD).
- **Acessibilidade (meta AA do PRD).** Os campos de formulário têm rótulo visível, e a busca e os seletores de status têm rótulo para leitores de tela. Botões e itens do menu têm pelo menos 44 px de altura. Todos os textos passam no contraste mínimo de 4,5:1 (o menor é 5:1).
- **Dados coerentes entre telas.** A professora é a Camila, a [persona principal](01-discovery/personas.md), com 12 alunos ativos. O Painel e Pagamentos mostram os mesmos números: R$ 2.680 recebidos, 9 alunos pagaram e 3 estão pendentes.

## O que o protótipo revelou para o código

Desenhar as telas antes mostrou ajustes que valem para o app real:

| Descoberta | Onde entra |
|---|---|
| A borda atual dos campos (`#e3e1ea`) tem contraste baixo demais com o fundo branco; o protótipo usa `#8a8799`, que passa no mínimo de 3:1 | Semana 6, polimento de UX |
| A lista de pendentes precisa da data e do valor do último pagamento de cada aluno: é uma consulta com agregação | Semana 5 |
| O Painel destaca a próxima aula do dia, então a API de aulas precisa ordenar por horário e filtrar por data | Semanas 4 e 6 |
| Arquivar precisa de mensagem de confirmação ("o histórico continua salvo"), senão a professora acha que perdeu os dados | Semana 2 |
| A busca de alunos deve ignorar acentos ("joao" encontra "João") | Semana 2 |

## Teste de usabilidade com o protótipo

Junto com o [roteiro de entrevista](01-discovery/roteiro-entrevista.md), peça para um professor fazer, sem ajuda, três tarefas:

1. Cadastrar uma aluna nova chamada Paula, de inglês, nível A2.
2. Marcar a aula das 14:00 de hoje como realizada.
3. Descobrir quem ainda não pagou dezembro e registrar o pagamento do Felipe.

Anote onde a pessoa hesita ou erra. Cada hesitação é uma pergunta para o próximo ajuste de tela.

## Limitações

- Nada é salvo: ao recarregar, as telas voltam aos dados de exemplo.
- Clicar em qualquer aluno abre a ficha da Ana Souza, que serve de modelo para todas.
- Os botões **Editar** e **Arquivar** da ficha são só visuais. Arquivar funciona na lista de alunos.
- Os dados são fictícios.
