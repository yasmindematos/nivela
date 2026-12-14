# Design: UX, UI e design system

Esta pasta registra como a Nivela é desenhada e por quê. Ela nasceu de uma revisão do [protótipo](../07-prototipo.md): primeiro desenhamos as telas, depois avaliamos o que funcionava, o que confundia e o que excluía pessoas, e transformamos as respostas em regras reutilizáveis.

## Princípios de design

Cada decisão de interface deve passar por estes cinco princípios. Quando dois entram em conflito, vale a ordem da lista.

1. **Acessível por padrão.** WCAG 2.2 nível AA é requisito, não polimento de fim de projeto.
2. **Status nunca só por cor.** Todo estado (aula realizada, pagamento pendente, nível) tem cor, ícone ou texto, e nunca depende só da cor.
3. **Rápido entre uma aula e outra.** A professora usa a Nivela no intervalo de 10 minutos entre alunos, muitas vezes no celular. As tarefas frequentes cabem em 1 ou 2 toques.
4. **Errar sem medo.** Ações reversíveis mostram **Desfazer** em vez de pedir confirmação.
5. **Uma tarefa por tela, a próxima ação à vista.** Vem da [visão do produto](../00-visao-do-produto.md): simples antes de completo.

## Documentos

| Documento | O que tem |
|---|---|
| [Revisão de UX](ux.md) | Avaliação heurística do protótipo, fluxos repensados, onboarding, celular, voz e tom |
| [Cores](cores.md) | A identidade roxo místico, como a paleta evoluiu, escalas, tokens, regras de uso, cores de status e de nível, tabela de contraste |
| [Design system](design-system.md) | Tipografia, espaçamento, raios, ícones, movimento e os 13 componentes (gráficos incluídos) com estados e regras de acessibilidade |
| [Acessibilidade](acessibilidade.md) | Checklist WCAG 2.2 AA aplicado à Nivela, como testar e definição de pronto |
| [ADR-0005](../04-arquitetura/adr/0005-design-tokens-css.md) | Por que os tokens são variáveis CSS, sem biblioteca de componentes |
| [ADR-0008](../04-arquitetura/adr/0008-identidade-roxo-mistico.md) | Por que a marca trocou o índigo pelo roxo místico |

## Onde o design system vive

| Lugar | Para quê |
|---|---|
| [`frontend/src/styles/tokens.css`](../../frontend/src/styles/tokens.css) | **Fonte da verdade.** Todas as cores, tamanhos e espaçamentos em variáveis CSS |
| [`frontend/src/index.css`](../../frontend/src/index.css) | Componentes do app usando os tokens |
| Quadro "0 · Design system" no [protótipo](../07-prototipo.md) | Referência visual: escalas, status, níveis e componentes desenhados |

Regra: se um valor de cor, tamanho ou espaçamento não existe em `tokens.css`, ele não entra no código. Precisa de um novo? Crie o token, documente aqui e só então use.

## O que mudou do protótipo v1 para o v2

| Antes (v1) | Depois (v2) | Por quê |
|---|---|---|
| Fundo bege quente `#f7f6f3` com cinzas arroxeados | Neutros frios derivados do índigo, fundo `#f6f6f9` | Uma temperatura de cor só; a interface fica mais coerente |
| "Agendada" em roxo, a mesma cor dos botões | "Agendada" em cinza com ícone de relógio | O roxo fica reservado para ação e seleção; status não parece botão |
| Status só com cor e texto | Cor, ícone e texto | Funciona para quem não distingue vermelho e verde |
| Nível como texto (`B1`) | Selo com escala de índigo: quanto mais escuro, mais avançado | Leitura rápida de progresso, ligada à promessa "um nível acima" |
| Borda de campo `#e3e1ea` (1,29:1) | `#8a8799` (3,5:1) | WCAG 1.4.11 pede 3:1 para identificar campos |
| Texto do corpo e dos campos em 15 px | 16 px | Legibilidade, e o iPhone não dá zoom em campos de 16 px ou mais |
| Arquivar e registrar pagamento sem volta | Aviso com **Desfazer** | Controle e liberdade sem diálogo de confirmação |
| Fechar uma aula exigia duas telas | "Marcar realizada" direto no Painel | É a tarefa mais frequente do dia |
| Busca só com placeholder | Rótulo visível e contagem de resultados anunciada | O placeholder some ao digitar |
| Seletor de status sem seta, com 36 px | Chip com seta e ícone, 44 px | Parece um controle e é fácil de tocar |
