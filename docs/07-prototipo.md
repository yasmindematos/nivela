# Protótipo do MVP

> **[Abrir o protótipo clicável](https://claude.ai/artifact/CvrD1XiSCCSvRdUfAQmGPP)**: abra a tela **1 · Entrar** em *Play* e clique em **Entrar**. O menu lateral leva às outras telas.
>
> Esta é a **versão 3**, focada no [dia a dia do professor](02-prd/prd-dia-a-dia.md): a tela inicial virou **Meu dia**, fechar uma aula virou registro de diário e as mensagens para o aluno saem prontas. O que mudou está em [Versão 3](#versão-3-o-dia-a-dia-do-professor). A [Versão 2](#versão-2-revisão-de-ux-cores-e-acessibilidade) trouxe a revisão de UX, cores e acessibilidade.

## Por que prototipar antes de programar

O código da Nivela é construído uma semana por vez ([roadmap](05-roadmap.md)). Sem um protótipo, cada tela seria desenhada só na semana em que fosse programada, e problemas de fluxo apareceriam tarde, quando mudar custa mais.

O protótipo serve para três coisas:

1. **Validar o fluxo inteiro agora.** Dá para percorrer o critério de sucesso do [PRD](02-prd/prd-mvp.md) (cadastrar alunos, fechar as aulas da semana com registro, ver quem está pendente) antes de existir backend para isso.
2. **Testar com professores.** É um roteiro pronto para o teste de usabilidade descrito abaixo.
3. **Guiar a construção.** Cada semana do roadmap tem uma tela de referência.

## As telas

| Tela | O que dá para fazer no protótipo | User stories | Semana do roadmap |
|---|---|---|---|
| 0 · Design system | Ver a paleta, os status, os selos de nível, a tipografia e os componentes | (todas) | 6 |
| 1 · Entrar | Alternar entre entrar e criar conta; mostrar ou ocultar a senha | US-01, US-02 | 3 |
| 2 · Meu dia | Ver a próxima aula com "onde vocês pararam"; fechar uma aula (realizada, falta ou remarcada) com conteúdo, dever e nota só sua; desfazer; gerar o lembrete e o resumo para o WhatsApp; ver pendências de aulas e de pagamentos | US-06, US-09, US-11 a US-16 | 4, 6 e 7 |
| 3 · Alunos | Buscar por nome (com ou sem acento), cadastrar, arquivar e reativar, mostrar arquivados; desfazer a última ação | US-03, US-04 | 1 e 2 |
| 4 · Ficha e diário do aluno | Ver dados, pagamentos e o diário de aulas (conteúdo, dever e nota só sua); gerar o lembrete e o resumo da última aula | US-14, US-15, US-16 | 7 |
| 5 · Aulas da semana | Mudar o status de cada aula e registrar uma aula nova | US-05, US-06 | 4 |
| 6 · Pagamentos | Registrar o pagamento de um aluno pendente, ver o total recalculado e desfazer | US-07, US-08 | 5 |
| 7 · Painel do mês | Ver quem pede atenção hoje; trocar entre novembro e dezembro e ver o recebido, as aulas, as faltas, o registro, as aulas por semana e a receita de 6 meses; abrir cada gráfico como tabela | US-18 a US-21 | 6 |

### Como cada tela ficou

<details open>
<summary><b>1 · Entrar</b></summary>

![Tela de entrar: painel escuro com a proposta da Nivela e o formulário de login](img/prototipo-entrar.png)
</details>

<details open>
<summary><b>2 · Meu dia</b></summary>

![Meu dia: próxima aula com onde vocês pararam, agenda de hoje e pendências](img/prototipo-meu-dia.png)
</details>

<details>
<summary><b>3 · Alunos</b></summary>

![Lista de alunos com busca, nível de cada um e a opção de mostrar arquivados](img/prototipo-alunos.png)
</details>

<details>
<summary><b>4 · Ficha e diário do aluno</b></summary>

![Ficha da Ana Souza com dados, pagamentos e o diário de aulas](img/prototipo-ficha-do-aluno.png)
</details>

<details>
<summary><b>5 · Aulas da semana</b></summary>

![Aulas da semana por dia, com o status de cada aula](img/prototipo-aulas-da-semana.png)
</details>

<details>
<summary><b>6 · Pagamentos</b></summary>

![Pagamentos de dezembro: recebidos, pendentes e total](img/prototipo-pagamentos.png)
</details>

<details>
<summary><b>7 · Painel do mês</b></summary>

![Painel do mês com alunos que pedem atenção, números do mês e gráficos](img/prototipo-painel-do-mes.png)
</details>

<details>
<summary><b>0 · Design system</b></summary>

![Design system: cores ametista, noite e dourado, status, níveis, tipografia e componentes](img/prototipo-design-system.png)
</details>

<sub>Imagens geradas a partir das telas do protótipo, com os dados de exemplo.</sub>

## Decisões de design

- **Mesma identidade do app.** O protótipo usa os mesmos tokens do frontend (`frontend/src/styles/tokens.css`): ametista `#5a2a8a` só para ação e seleção, menu lateral noite `#2b1a3f` com detalhe dourado, fundo `#f7f5f9`, texto `#1f1828`. A paleta inteira e o porquê de cada cor estão em [Cores](08-design/cores.md).
- **Status nunca só por cor.** Cada status de aula tem cor, ícone e texto: *Agendada* (cinza, relógio), *Realizada* (verde, visto), *Falta* (vermelho, X), *Remarcada* (âmbar, setas) e, desde a versão 3, *Para fechar* (âmbar, círculo com !). Quem não distingue cores ainda lê o status.
- **Pendência como o PRD define.** Pendente é o aluno ativo sem pagamento registrado no mês. A tela mostra essa regra por escrito, abaixo do título.
- **Sugestão de valor.** Ao registrar um pagamento, o valor vem preenchido com o do último pagamento do aluno. Assim a professora não digita o mesmo número todo mês, sem que a Nivela precise de um campo de mensalidade (os modelos de cobrança variam; ver riscos no PRD).
- **Acessibilidade (meta WCAG 2.2 AA).** Os campos de formulário, a busca incluída, têm rótulo visível; os seletores de status têm rótulo para leitores de tela. Botões, seletores e itens do menu têm pelo menos 44 px de altura. Todos os textos passam no contraste mínimo de 4,5:1, e as bordas de campo passam no de 3:1. As telas com menu têm o link "Pular para o conteúdo", e os avisos são anunciados por leitores de tela. O checklist completo está em [Acessibilidade](08-design/acessibilidade.md).
- **Dados coerentes entre telas.** A professora é a Camila, a [persona principal](01-discovery/personas.md), com 12 alunos ativos. Meu dia e Pagamentos mostram os mesmos números: R$ 2.680 recebidos, 9 alunos pagaram e 3 estão pendentes. O "onde vocês pararam" da Ana, em Meu dia, é a última entrada do diário na ficha dela.
- **Agora são 12:00 de segunda, 14/12.** O protótipo usa o mesmo relógio parado dos testes do backend. Por isso a aula das 10:00 da Gabriela já terminou e aparece *Para fechar*, e a próxima aula é a da Ana, às 14:00.

## O que o protótipo revelou para o código

Desenhar as telas antes mostrou ajustes que valem para o app real:

| Descoberta | Onde entra |
|---|---|
| A borda dos campos (`#e3e1ea`) tinha contraste baixo demais com o fundo branco (1,3:1). Agora é o token `--color-border-field` (`#8a8799`, 3,5:1) | ✅ Aplicada no app na [revisão de design](08-design/README.md) |
| A lista de pendentes precisa da data e do valor do último pagamento de cada aluno: é uma consulta com agregação | Semana 5 |
| Meu dia destaca a próxima aula do dia, então a API de aulas precisa ordenar por horário e filtrar por data | ✅ `GET /lessons` e `GET /my-day` |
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

## Versão 3: o dia a dia do professor

A pergunta desta versão foi: o que faz a professora abrir a Nivela **todo dia**, e não só no fim do mês? A resposta, com o raciocínio completo, está no [PRD do dia a dia](02-prd/prd-dia-a-dia.md): a Nivela precisa estar presente **antes** da aula (lembrar onde parou), **depois** (registrar em segundos) e **entre** as aulas (falar com o aluno). No protótipo, isso virou:

| Mudança | Por quê | Detalhe |
|---|---|---|
| Nova identidade **roxo místico**: ametista para ação, menu lateral noite, logo e foco do menu em dourado | O índigo era acessível, mas genérico. A nova paleta dá personalidade e passa no mesmo contraste | [Cores](08-design/cores.md), [ADR-0008](04-arquitetura/adr/0008-identidade-roxo-mistico.md) |
| **Painel** virou **Meu dia**, também no menu de todas as telas | O nome diz o que a tela responde: "o que eu tenho hoje?" | [PRD, E5](02-prd/prd-dia-a-dia.md#e5-meu-dia) |
| Tela nova **7 · Painel do mês**, no fim do menu | Meu dia é para hoje; o Painel é para a sexta à tarde e o fim do mês. Fica no fim do menu porque é usado bem menos vezes | [Painel do mês](02-prd/prd-painel.md) |
| Cartão **Próxima aula** com "Onde vocês pararam": o que trabalharam, o dever e a nota só sua da última aula | Antes, a professora abria o caderno ou o WhatsApp para lembrar. Agora o contexto está na primeira tela | US-11 |
| **Fechar aula** no lugar de "Marcar realizada": status (Realizada, Falta, Remarcada), o que trabalharam, dever e nota só sua, na mesma tela | Fechar a aula já é o registro do diário. Uma ação em vez de duas | US-13, [ADR-0006](04-arquitetura/adr/0006-diario-na-tabela-de-aulas.md) |
| Chips com os assuntos já usados com o aluno ("+ Present perfect") | Toque em vez de digitação, para caber nos 5 minutos entre aulas | US-13 |
| Em *Falta* e *Remarcada*, o formulário esconde conteúdo e dever | Aula que não aconteceu não tem conteúdo. Menos campos, menos dúvida | US-13 |
| Status novo **Para fechar** (âmbar, ícone de alerta) | Aula que já terminou e continua agendada é uma pendência, não uma aula futura | US-12 |
| Coluna **Pendências**: aulas para fechar e pagamentos do mês | O que precisa de ação fica junto, separado do que é só informação | US-12 |
| **Enviar resumo** no aviso depois de salvar, e **Lembrete no WhatsApp** na próxima aula | A mensagem sai pronta e editável. A nota só sua nunca entra nela, e a tela diz isso | US-15, US-16, [ADR-0007](04-arquitetura/adr/0007-mensagens-por-link-do-whatsapp.md) |
| A ficha do aluno ganhou o **Diário de aulas** | O histórico mostra conteúdo, dever e nota só sua separados, com a nota em uma caixa tracejada com cadeado | US-14 |
| "Anotar o conteúdo da próxima aula" saiu da ficha | O registro acontece ao fechar a aula, não antes. Planejar aulas ficou para o backlog | [Roadmap](05-roadmap.md) |

### Como o protótipo simula o WhatsApp

No app real, **Abrir no WhatsApp** abre um link `wa.me` com o texto pronto, e a professora revisa e envia do próprio número ([ADR-0007](04-arquitetura/adr/0007-mensagens-por-link-do-whatsapp.md)). O protótipo não abre o WhatsApp: ele mostra um aviso explicando o que aconteceria, para que ninguém envie uma mensagem de verdade durante um teste.

## Teste de usabilidade com o protótipo

Junto com o [roteiro de entrevista](01-discovery/roteiro-entrevista.md), peça para um professor fazer, sem ajuda, cinco tarefas:

1. Cadastrar uma aluna nova chamada Paula, de inglês, nível A2.
2. Fechar a aula das 10:00 de hoje (Gabriela) como realizada, anotando o que trabalharam e o dever, e enviar o resumo para ela.
3. Antes da aula das 14:00, descobrir qual foi o dever de casa da Ana.
4. Descobrir quem ainda não pagou dezembro e registrar o pagamento do Felipe.
5. Descobrir quantas faltas houve em novembro e dizer qual aluno chamaria esta semana.

Anote onde a pessoa hesita ou erra. Cada hesitação é uma pergunta para o próximo ajuste de tela. Na tarefa 2, cronometre: a meta da [US-13](02-prd/prd-dia-a-dia.md) é fechar a aula em até 30 segundos.

## Limitações

- Nada é salvo: ao recarregar, as telas voltam aos dados de exemplo.
- Clicar em qualquer aluno abre a ficha da Ana Souza, que serve de modelo para todas.
- Os botões **Editar** e **Arquivar** da ficha são só visuais. Arquivar funciona na lista de alunos.
- **Desfazer** volta só a última ação.
- Os chips de assunto e o "onde vocês pararam" usam dados fixos de exemplo. A aula fechada em Meu dia não aparece no diário da ficha, porque cada tela do protótipo guarda o próprio estado.
- **Abrir no WhatsApp** e **Copiar texto** só mostram um aviso.
- A navegação inferior para celular e o checklist de primeiros passos estão decididos em [UX](08-design/ux.md), mas ainda não aparecem no protótipo.
- Os dados são fictícios.
