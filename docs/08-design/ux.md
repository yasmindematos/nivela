# Revisão de UX

## Método

Avaliamos o protótipo v1 com duas lentes:

1. **Jornada da persona.** Um dia de trabalho da [Camila](../01-discovery/personas.md), a persona principal, do primeiro aluno da manhã ao fechamento do mês.
2. **Avaliação heurística.** As 10 heurísticas de usabilidade de Jakob Nielsen, com a escala de severidade dele: 0 (não é problema) a 4 (catástrofe, corrigir antes de lançar).

> 💡 Avaliação heurística não substitui teste com usuários reais. Ela encontra problemas óbvios rápido e barato; o [teste de usabilidade](../07-prototipo.md#teste-de-usabilidade-com-o-protótipo) com professores confirma (ou derruba) as decisões.

## A jornada: um dia da Camila

| Momento | O que ela precisa | Onde, na Nivela | Contexto de uso |
|---|---|---|---|
| 7h50, antes da 1ª aula | Saber quem vem hoje e onde parou com cada aluno | Meu dia | Celular, café na mão |
| 9h00, entre duas aulas | Fechar a aula: status, conteúdo e dever | Meu dia → **Fechar aula** | Celular, 5 a 10 minutos livres |
| Aluno cancela pelo WhatsApp | Marcar *remarcada* ou *falta* | Aulas | Celular, no meio de outra conversa |
| Domingo à noite | Planejar a semana | Aulas e Ficha | Computador, com calma |
| Começo do mês | Ver quem não pagou e registrar o que entrou | Pagamentos | Computador ou celular |

Conclusão: as tarefas **frequentes e curtas** (status de aula, pagamento) acontecem no celular, com pouco tempo. As tarefas **raras e longas** (cadastro, planejamento) acontecem no computador. O design precisa ser excelente no celular para as primeiras.

## Achados da avaliação heurística

| # | Heurística | Problema no protótipo v1 | Sev. | Decisão |
|---|---|---|---|---|
| 1 | Consistência e padrões | "Agendada" usava o roxo da marca, o mesmo dos botões e do item ativo do menu. O status parecia clicável ou selecionado | 2 | Agendada vira cinza com ícone de relógio. Roxo é só para ação e seleção ([cores](cores.md#regras-de-uso)) |
| 2 | Controle e liberdade | Arquivar aluno e registrar pagamento não tinham volta | 3 | Aviso com botão **Desfazer** logo após a ação, em vez de diálogo "Tem certeza?" |
| 3 | Consistência e padrões | O status da aula era um seletor colorido sem seta, com 36 px: não parecia um controle | 2 | Chip-seletor com seta, ícone e 44 px de altura |
| 4 | Prevenção de erros | Senha sem opção de mostrar; campos sem `autocomplete`, então o gerenciador de senhas não ajudava | 2 | Botão **Mostrar** na senha e `autocomplete` em nome, e-mail e senha |
| 5 | Reconhecer em vez de lembrar | A busca tinha só placeholder, que some ao digitar | 2 | Rótulo visível "Buscar aluno" e contagem de resultados anunciada para leitores de tela |
| 6 | Flexibilidade e eficiência | Fechar uma aula (status e conteúdo) exigia passar por duas telas | 3 | Botão **Marcar realizada** em cada aula de hoje, no Painel, com atalho para anotar o conteúdo |
| 7 | Estética e minimalismo | Fundo bege quente com cinzas arroxeados frios: duas temperaturas de cor brigando | 1 | Neutros frios derivados do índigo |
| 8 | Reconhecer, diagnosticar e recuperar erros | No app, um nome só com espaços era recusado em silêncio, sem mensagem | 3 | Mensagem junto do campo: "Informe o nome do aluno." (já aplicado no código) |
| 9 | Ajuda e documentação | O primeiro acesso mostra um painel vazio que não diz por onde começar | 3 | Checklist "Primeiros passos" no painel vazio (ver [onboarding](#primeiro-acesso-onboarding)) |
| 10 | Correspondência com o mundo real | Nível era só texto (`A1`, `C2`), sem leitura rápida de progresso | 1 | Selo de nível com escala de cor por grupo CEFR |
| 11 | Flexibilidade e eficiência | No celular, o menu lateral empilha no topo e empurra o conteúdo para baixo | 3 | No app: barra de navegação inferior no celular (ver [celular](#celular-primeiro-para-as-tarefas-curtas)) |

Os achados de severidade 3 entram no roadmap antes do deploy (semana 8). Os de severidade 1 e 2 entram quando a tela correspondente for programada.

## Fluxos repensados

### Fechar uma aula

É a tarefa mais repetida do produto: com 20 alunos, são cerca de 20 vezes por semana.

| | v1 | v2 |
|---|---|---|
| Passos | Menu → Aulas → achar o dia → trocar status → Menu → Alunos → achar o aluno → anotar | Painel → **Marcar realizada** → **Anotar conteúdo** (opcional) |
| Telas | 3 | 1 ou 2 |

O conteúdo da aula continua opcional: obrigar a anotar na hora atrasaria a professora entre duas aulas.

**v3 (o dia a dia):** o painel virou **Meu dia** e fechar a aula virou um painel só, com status, o que trabalhamos, dever e uma nota privada. Depois de salvar, o aviso oferece **Enviar resumo** e **Desfazer**. O motivo está em [A Nivela no dia a dia](../02-prd/prd-dia-a-dia.md).

| | v2 | v3 |
|---|---|---|
| Passos | Painel → Marcar realizada → Anotar conteúdo (na Ficha) | Meu dia → **Fechar aula** → Salvar |
| Telas | 1 ou 2 | 1 |
| Registra o dever? | Não | Sim, e ele volta como "onde vocês pararam" na próxima aula |

### Cobrar pendentes

- **Pendente usa âmbar (atenção), não vermelho (erro).** Atraso de pagamento é normal na vida de professor autônomo; o vermelho comunicaria um problema grave e deixaria a tela ansiosa. Vermelho fica para falhas e faltas.
- O valor vem preenchido com o último pagamento do aluno (WCAG 3.3.7, entrada redundante).
- Depois de registrar, o aviso mostra **Desfazer**, para o caso de clicar no aluno errado.

### Primeiro acesso (onboarding)

O [evento de ativação](../03-metricas.md#evento-de-ativação-momento-aha) é: cadastrar 3 alunos **e** fechar 1 aula com registro em até 7 dias. O Meu dia vazio deve levar a professora direto até ele:

```
Primeiros passos                                 1 de 4
✓ Crie sua conta
○ Cadastre 3 alunos           [Cadastrar aluno]
○ Agende sua primeira aula    [Agendar aula]
○ Feche a aula com o que vocês trabalharam
```

- Cada item tem um botão que leva à ação, não só um texto.
- A barra de progresso conta os passos concluídos.
- O checklist some quando os passos terminam e não volta.
- Opcional: oferecer dados de exemplo ("ver como fica com 5 alunos") para quem quer explorar antes. Essa ideia vem dos riscos do [PRD](../02-prd/prd-mvp.md).

Implementação: semana 6, junto do Dashboard.

### Celular primeiro para as tarefas curtas

- Abaixo de 640 px, o menu lateral vira uma **barra inferior** com 5 itens (Meu dia, Alunos, Aulas, Pagamentos, Painel), ao alcance do polegar. Cinco é o máximo: com mais, os rótulos ficam pequenos demais para ler e tocar.
- A barra inferior não pode cobrir o campo em foco (WCAG 2.4.11): o conteúdo ganha `scroll-padding-bottom` da altura da barra.
- Tabelas rolam na horizontal dentro do próprio card; a página nunca rola para o lado.
- Alvos de toque têm 44 × 44 px no mínimo.

> O protótipo é desenhado para computador. A barra inferior é uma decisão para o app, a ser feita na semana 6.

## Voz e tom

A Nivela fala como uma colega organizada: direta, gentil e sem jargão técnico.

| Situação | Faça | Evite |
|---|---|---|
| Botões | Verbo e objeto: **Salvar aluno**, **Registrar pagamento** | OK, Enviar, Confirmar |
| Erro | Diga o que fazer: "Informe o nome do aluno." | "Campo inválido", "Erro 422" |
| Sucesso | Diga o que aconteceu e como voltar: "Aluno arquivado: Ana Souza. O histórico continua salvo. **Desfazer**" | "Operação realizada com sucesso!" |
| Vazio | Explique a tela e ofereça uma ação: "Nenhum aluno ainda. Cadastre o primeiro acima." | "Sem dados" |
| Tratamento | "você" | "o usuário", "prezado professor" |

### Formatos

| Tipo | Formato | Exemplo |
|---|---|---|
| Data | dd/mm, ou dia da semana por extenso quando ajuda | 14/12, segunda-feira |
| Hora | 24 h | 18:30 |
| Dinheiro | `Intl.NumberFormat('pt-BR', { style: 'currency', currency: 'BRL' })` | R$ 1.280,00 |
| Nível | Padrão CEFR, sempre com a letra e o número | B1 |

### Glossário

Use sempre os mesmos termos, em todas as telas: **aluno**, **aula**, **nível**, **pagamento**, **pendente**, **arquivar** (nunca "excluir", porque o histórico fica salvo), **realizada**, **falta**, **remarcada**, **agendada**.
