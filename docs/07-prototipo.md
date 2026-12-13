# Protótipo do MVP

> **[Abrir o protótipo clicável](https://claude.ai/artifact/CvrD1XiSCCSvRdUfAQmGPP)**: abra a tela **1 · Entrar** em *Play* e clique em **Entrar**. O menu lateral leva às outras telas.
>
> Esta é a **versão 2**, refeita depois da [revisão de UX, cores e acessibilidade](08-design/README.md). O que mudou está em [Versão 2](#versão-2-revisão-de-ux-cores-e-acessibilidade).

## Por que prototipar antes de programar

O código da Nivela é construído uma semana por vez ([roadmap](05-roadmap.md)). Sem um protótipo, cada tela seria desenhada só na semana em que fosse programada, e problemas de fluxo apareceriam tarde, quando mudar custa mais.

O protótipo serve para três coisas:

1. **Validar o fluxo inteiro agora.** Dá para percorrer o critério de sucesso do [PRD](02-prd/prd-mvp.md) (cadastrar alunos, registrar a semana de aulas, ver quem está pendente) antes de existir backend para isso.
2. **Testar com professores.** É um roteiro pronto para o teste de usabilidade descrito abaixo.
3. **Guiar a construção.** Cada semana do roadmap tem uma tela de referência.

## As telas

| Tela | O que dá para fazer no protótipo | User stories | Semana do roadmap |
|---|---|---|---|
| 0 · Design system | Ver a paleta, os status, os selos de nível, a tipografia e os componentes | (todas) | 6 |
| 1 · Entrar | Alternar entre entrar e criar conta; mostrar ou ocultar a senha | US-01, US-02 | 3 |
| 2 · Painel | Ver as aulas de hoje, o total recebido no mês e os alunos pendentes; marcar a aula como realizada ali mesmo | US-06, US-09 | 6 |
| 3 · Alunos | Buscar por nome (com ou sem acento), cadastrar, arquivar e reativar, mostrar arquivados; desfazer a última ação | US-03, US-04 | 1 e 2 |
| 4 · Ficha do aluno | Ver dados, pagamentos e histórico de aulas; anotar o conteúdo da próxima aula | US-10 | 7 |
| 5 · Aulas da semana | Mudar o status de cada aula e registrar uma aula nova | US-05, US-06 | 4 |
| 6 · Pagamentos | Registrar o pagamento de um aluno pendente, ver o total recalculado e desfazer | US-07, US-08 | 5 |

## Decisões de design

- **Mesma identidade do app.** O protótipo usa os mesmos tokens do frontend (`frontend/src/styles/tokens.css`): índigo `#4b3fd1` só para ação e seleção, fundo `#f6f6f9`, texto `#1f1d2b`. A paleta inteira e o porquê de cada cor estão em [Cores](08-design/cores.md).
- **Status nunca só por cor.** Cada status de aula tem cor, ícone e texto: *Agendada* (cinza, relógio), *Realizada* (verde, visto), *Falta* (vermelho, X), *Remarcada* (âmbar, setas). Quem não distingue cores ainda lê o status.
- **Pendência como o PRD define.** Pendente é o aluno ativo sem pagamento registrado no mês. A tela mostra essa regra por escrito, abaixo do título.
- **Sugestão de valor.** Ao registrar um pagamento, o valor vem preenchido com o do último pagamento do aluno. Assim a professora não digita o mesmo número todo mês, sem que a Nivela precise de um campo de mensalidade (os modelos de cobrança variam; ver riscos no PRD).
- **Acessibilidade (meta WCAG 2.2 AA).** Os campos de formulário, a busca incluída, têm rótulo visível; os seletores de status têm rótulo para leitores de tela. Botões, seletores e itens do menu têm pelo menos 44 px de altura. Todos os textos passam no contraste mínimo de 4,5:1, e as bordas de campo passam no de 3:1. As telas com menu têm o link "Pular para o conteúdo", e os avisos são anunciados por leitores de tela. O checklist completo está em [Acessibilidade](08-design/acessibilidade.md).
- **Dados coerentes entre telas.** A professora é a Camila, a [persona principal](01-discovery/personas.md), com 12 alunos ativos. O Painel e Pagamentos mostram os mesmos números: R$ 2.680 recebidos, 9 alunos pagaram e 3 estão pendentes.

## O que o protótipo revelou para o código

Desenhar as telas antes mostrou ajustes que valem para o app real:

| Descoberta | Onde entra |
|---|---|
| A borda dos campos (`#e3e1ea`) tinha contraste baixo demais com o fundo branco (1,3:1). Agora é o token `--color-border-field` (`#8a8799`, 3,5:1) | ✅ Aplicada no app na [revisão de design](08-design/README.md) |
| A lista de pendentes precisa da data e do valor do último pagamento de cada aluno: é uma consulta com agregação | Semana 5 |
| O Painel destaca a próxima aula do dia, então a API de aulas precisa ordenar por horário e filtrar por data | Semanas 4 e 6 |
| Arquivar precisa de mensagem de confirmação ("o histórico continua salvo") e de **Desfazer**, senão a professora acha que perdeu os dados | Semana 2 |
| A busca de alunos deve ignorar acentos ("joao" encontra "João") | Semana 2 |

## Versão 2: revisão de UX, cores e acessibilidade

A primeira versão passou por uma avaliação heurística (as 10 heurísticas de Nielsen) e por um checklist WCAG 2.2 AA. Os achados e as decisões estão em [docs/08-design](08-design/README.md). No protótipo, isso virou:

| Mudança | Por quê | Detalhe |
|---|---|---|
| Nova paleta: neutros frios, índigo só para ação, âmbar para atenção | O roxo aparecia em tudo e perdia o peso de "clique aqui" | [Cores](08-design/cores.md) |
| Status com ícone; *Agendada* passou de roxo para cinza | Roxo em status competia com os botões; o ícone ajuda quem não distingue cores | [Cores](08-design/cores.md) |
| Selo de nível em tons de índigo, do A1 claro ao C2 escuro | O nível vira uma informação de relance, sem precisar ler | [Design system](08-design/design-system.md) |
| "Marcar realizada" direto no Painel, com link "Anotar conteúdo" | Fechar uma aula levava três telas; agora leva um clique | [UX](08-design/ux.md) |
| **Desfazer** depois de arquivar, cadastrar e registrar pagamento | Errar sem medo, em vez de caixas de confirmação | [UX](08-design/ux.md) |
| Busca com rótulo visível e contagem anunciada ("3 alunos encontrados") | Quem usa leitor de tela sabe o resultado sem procurar | [Acessibilidade](08-design/acessibilidade.md) |
| Link "Pular para o conteúdo", seletor de status com 44 px e seta visível, botão para mostrar a senha | Teclado, toque e menos erro de digitação | [Acessibilidade](08-design/acessibilidade.md) |
| Campos com fonte de 16 px | Abaixo disso o iPhone dá zoom ao tocar no campo | [Design system](08-design/design-system.md) |
| Nova prancheta **0 · Design system** | Uma referência visual dos tokens e componentes para quem programa | [Design system](08-design/design-system.md) |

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
- **Desfazer** volta só a última ação.
- A navegação inferior para celular e o checklist de primeiros passos estão decididos em [UX](08-design/ux.md), mas ainda não aparecem no protótipo.
- Os dados são fictícios.
