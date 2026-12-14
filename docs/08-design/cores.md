# Cores

## A identidade: roxo místico

A Nivela usa um **ametista** profundo como cor de ação, o menu lateral em **roxo-noite** e um detalhe **dourado**. A troca do índigo por esta paleta está registrada no [ADR-0008](../04-arquitetura/adr/0008-identidade-roxo-mistico.md).

## O racional

- **Ametista é a marca.** Um roxo profundo remete a transformação e descoberta, o que combina com aprender uma língua e com a promessa "Cada aluno, um nível acima". Ele também afasta a Nivela das ferramentas de gestão genéricas, quase todas azuis. O tom `#5a2a8a` tem 9,85:1 sobre o branco, mais que o índigo anterior (7,17:1).
- **Noite no menu.** O menu lateral em `#2b1a3f` dá o clima místico e separa a navegação do conteúdo sem precisar de bordas. A área onde a professora lê e digita continua clara.
- **Dourado só como detalhe.** O dourado aparece no logo, no ícone do item ativo e no anel de foco do menu. Sobre branco ele tem só 1,91:1, então nunca vira texto nem borda fora da noite.
- **Neutros puxados para o ametista.** Os cinzas têm um toque do mesmo violeta, então fundo, texto e marca parecem da mesma família.
- **Semânticas com papéis fixos.** Verde-azulado para sucesso, vermelho para erro, âmbar para atenção. O verde puxa para o azul para ficar mais distante do vermelho para quem tem deuteranopia (o daltonismo mais comum). Mesmo assim, toda cor de status vem com ícone e texto.

## Como a paleta chegou aqui

| Versão | Paleta | O que mudou e por quê |
|---|---|---|
| v1 (semana 1) | Roxo `#4b3fd1` solto, fundo bege | Primeira versão, sem escalas |
| v2 (revisão de design) | Índigo `#4b3fd1` com escalas e neutros frios | Resolveu quatro problemas de acessibilidade e coerência (abaixo) |
| v3 (atual) | Ametista `#5a2a8a`, menu noite, detalhe dourado | O índigo era acessível, mas sem personalidade: parecia mais um painel administrativo. O roxo místico dá identidade à marca e mantém todas as regras da v2 |

Os quatro problemas que a v2 resolveu, e que a v3 mantém resolvidos:

1. **Roxo sobrecarregado.** A cor da marca servia para botão, link, item ativo do menu **e** para o status "Agendada". Status parecia ação.
2. **Duas temperaturas.** Fundo bege quente (`#f7f6f3`) com cinzas arroxeados frios (`#6b6878`).
3. **Campos quase invisíveis.** A borda dos campos tinha contraste 1,29:1 com o branco. A WCAG pede 3:1 para identificar um campo.
4. **Sem escalas.** Cada cor era um valor solto, sem tons claros e escuros planejados, o que leva a "mais um hex" a cada tela nova.

## Escalas (tokens primitivos)

Os primitivos são a paleta crua. **Não use direto nos componentes**: use os tokens semânticos da próxima seção.

### Neutro

| Token | Hex | Uso típico |
|---|---|---|
| `--neutral-0` | `#ffffff` | Superfícies (cards, campos) |
| `--neutral-50` | `#f7f5f9` | Fundo da página |
| `--neutral-100` | `#efebf3` | Superfície sutil, hover, chip "Agendada" |
| `--neutral-200` | `#e4dceb` | Bordas decorativas e divisórias |
| `--neutral-300` | `#cbc2d4` | Ícones desativados |
| `--neutral-400` | `#8a8096` | **Borda de campo e de botão secundário** (3:1) |
| `--neutral-500` | `#675e72` | Texto secundário (mínimo permitido para texto) |
| `--neutral-700` | `#433a4f` | Texto de apoio forte |
| `--neutral-900` | `#1f1828` | Texto principal |

### Ametista (marca)

| Token | Hex | Uso típico |
|---|---|---|
| `--amethyst-50` | `#f5f0fa` | Nível A1, fundo de destaque suave |
| `--amethyst-100` | `#ebe2f5` | Seleção (aba, filtro), nível A2 |
| `--amethyst-200` | `#d9c7ec` | Nível B1 |
| `--amethyst-300` | `#c7b0e0` | Nível B2 |
| `--amethyst-600` | `#5a2a8a` | **Ação principal**, links, foco, nível C1 |
| `--amethyst-700` | `#471f6e` | Hover da ação, texto selecionado |
| `--amethyst-800` | `#36174f` | Nível C2, texto sobre os níveis A |
| `--amethyst-900` | `#26103a` | Texto sobre os níveis B |

### Noite e dourado (menu e detalhe da marca)

| Token | Hex | Uso típico |
|---|---|---|
| `--night-900` | `#2b1a3f` | Fundo do menu lateral e do painel do login |
| `--night-800` | `#3a2654` | Hover de item do menu |
| `--night-700` | `#47306a` | Item ativo do menu |
| `--night-200` | `#b9a8cf` | Texto secundário no menu (nome da conta, "Sair") |
| `--night-100` | `#e9def7` | Texto dos itens do menu |
| `--gold-400` | `#d9b86a` | Logo, ícone do item ativo, anel de foco no menu. **Só sobre a noite** |

### Semânticas

| Família | Fundo | Borda | Texto | Forte |
|---|---|---|---|---|
| Sucesso (verde-azulado) | `#e3f4ec` | | `#0b6b4f` | |
| Erro (vermelho) | `#fdecea` | | `#b42318` | |
| Atenção (âmbar) | `#fdf1dc` | `#f2d6a8` | `#8a4b00` | `#5c3200` |

## Tokens semânticos

São os nomes que o código usa. Eles dizem **para que** a cor serve, não **qual** cor é. Assim, um modo escuro no futuro troca só os valores, sem mexer em nenhum componente.

| Token | Valor | Para que serve |
|---|---|---|
| `--color-bg` | neutral-50 | Fundo da página |
| `--color-surface` | neutral-0 | Cards, campos, tabelas |
| `--color-surface-subtle` | neutral-100 | Hover, chip neutro |
| `--color-border` | neutral-200 | Divisórias e contorno de cards |
| `--color-border-field` | neutral-400 | Contorno de campos e botões secundários |
| `--color-text` | neutral-900 | Texto principal |
| `--color-text-secondary` | neutral-700 | Texto de apoio forte |
| `--color-text-muted` | neutral-500 | Rótulos, legendas, metadados |
| `--color-action` | amethyst-600 | Botão primário, links |
| `--color-action-hover` | amethyst-700 | Hover do botão primário |
| `--color-on-action` | neutral-0 | Texto sobre a cor de ação |
| `--color-selected-bg` / `--color-selected-text` | amethyst-100 / amethyst-700 | Aba selecionada, filtro ativo, opção escolhida |
| `--color-focus` | amethyst-600 | Anel de foco no conteúdo |
| `--color-success-bg` / `--color-success-text` | `#e3f4ec` / `#0b6b4f` | Realizada, pago, aviso de sucesso |
| `--color-danger-bg` / `--color-danger-text` | `#fdecea` / `#b42318` | Falta, erro de campo, falha |
| `--color-warning-bg` / `--color-warning-border` / `--color-warning-text` / `--color-warning-strong` | `#fdf1dc` / `#f2d6a8` / `#8a4b00` / `#5c3200` | Remarcada, pagamento pendente |
| `--color-nav-bg` / `--color-nav-text` / `--color-nav-text-muted` | night-900 / night-100 / night-200 | Menu lateral (e barra inferior no celular) |
| `--color-nav-hover-bg` | night-800 | Hover de item do menu |
| `--color-nav-selected-bg` / `--color-nav-selected-text` | night-700 / branco | Item da tela atual |
| `--color-nav-focus` | gold-400 | Anel de foco no menu: o ametista some sobre a noite |
| `--color-brand-accent` | gold-400 | Detalhe da marca sobre a noite (logo, ícone ativo) |

## Regras de uso

1. **Ametista é só para ação e seleção:** botão primário, link, seleção, foco. A exceção são os selos de nível, que usam a escala do ametista como régua. Nunca para status.
2. **Um botão primário por área.** Se há dois, um deles é secundário.
3. **Status sempre com cor, ícone e texto:**

   | Status da aula | Cor | Ícone |
   |---|---|---|
   | Agendada | Neutro | Relógio |
   | Realizada | Sucesso | Visto (✓) |
   | Falta | Erro | X |
   | Remarcada | Atenção | Setas em círculo |
   | Para fechar | Atenção | Círculo com ! |

   *Para fechar* não é um status salvo no banco: é uma aula *agendada* cujo horário já terminou. A tela calcula e destaca, porque é uma pendência ([PRD do dia a dia](../02-prd/prd-dia-a-dia.md)).

4. **Pendente é atenção, não erro.** Vermelho só para falha, erro de campo e falta.
5. **Texto nunca mais claro que `--color-text-muted`** (neutral-500).
6. **Campos ficam sobre branco ou sobre o fundo da página.** Sobre `neutral-100` a borda cai para 3,18:1, perto do limite.
7. **Dourado só sobre a noite.** No logo, no ícone do item ativo e no foco do menu. Nunca como texto, borda ou fundo na área clara (1,91:1 sobre branco).
8. **Foco muda com o fundo.** No conteúdo claro, o anel é ametista; no menu escuro, dourado. Os dois passam de 3:1.
9. **Gráficos seguem a função da cor.** Quantidade em ametista, uma cor só. Status da aula com as cores de status, em tons para preenchimento: realizada `#1d8a64`, falta `#d0453a`, remarcada `#d9902b`, nessa ordem de empilhamento. O trio passou no teste de daltonismo (diferença mínima entre vizinhos de 8,2 em deuteranopia). O âmbar tem 2,63:1 sobre o branco, então o gráfico sempre tem legenda e **Ver como tabela** ([design system](design-system.md#13-gráficos-e-números)).

## Níveis CEFR

O selo de nível usa a escala de ametista, **escurecendo conforme o aluno avança**. Os três grupos do CEFR viram três faixas de claridade: básico (A) claro, independente (B) médio e proficiente (C) escuro. A cor reforça a promessa "Cada aluno, um nível acima", mas o selo sempre mostra o texto do nível, então a cor nunca é a única informação.

| Nível | Grupo CEFR | Fundo | Texto | Contraste |
|---|---|---|---|---|
| A1 | Básico | amethyst-50 | amethyst-800 | 13,45:1 |
| A2 | Básico | amethyst-100 | amethyst-800 | 12,02:1 |
| B1 | Independente | amethyst-200 | amethyst-900 | 10,95:1 |
| B2 | Independente | amethyst-300 | amethyst-900 | 8,80:1 |
| C1 | Proficiente | amethyst-600 | branco | 9,85:1 |
| C2 | Proficiente | amethyst-800 | branco | 15,08:1 |

## Tabela de contraste

A WCAG 2.2 AA pede:
- **4,5:1** para texto normal;
- **3:1** para texto grande (24 px, ou 18,66 px em negrito);
- **3:1** para partes de componentes que identificam o controle (borda de campo, anel de foco, ícones que carregam informação).

Todos os pares usados na Nivela, calculados com a fórmula de luminância relativa da WCAG:

| Par | Frente sobre fundo | Contraste | Mínimo | |
|---|---|---|---|---|
| Texto principal | neutral-900 sobre branco | 17,22:1 | 4,5 | ✅ |
| Texto principal | neutral-900 sobre fundo | 15,89:1 | 4,5 | ✅ |
| Texto de apoio | neutral-700 sobre branco | 10,73:1 | 4,5 | ✅ |
| Texto secundário | neutral-500 sobre branco | 6,14:1 | 4,5 | ✅ |
| Texto secundário | neutral-500 sobre fundo | 5,67:1 | 4,5 | ✅ |
| Texto secundário | neutral-500 sobre neutral-100 | 5,22:1 | 4,5 | ✅ |
| Botão primário | branco sobre amethyst-600 | 9,85:1 | 4,5 | ✅ |
| Botão primário (hover) | branco sobre amethyst-700 | 12,43:1 | 4,5 | ✅ |
| Link | amethyst-600 sobre fundo | 9,09:1 | 4,5 | ✅ |
| Seleção | amethyst-700 sobre amethyst-100 | 9,90:1 | 4,5 | ✅ |
| Realizada | sucesso sobre seu fundo | 5,70:1 | 4,5 | ✅ |
| Falta | erro sobre seu fundo | 5,75:1 | 4,5 | ✅ |
| Remarcada / pendente | atenção sobre seu fundo | 6,09:1 | 4,5 | ✅ |
| Agendada | neutral-700 sobre neutral-100 | 9,12:1 | 4,5 | ✅ |
| Erro de campo | erro sobre branco | 6,57:1 | 4,5 | ✅ |
| Borda de campo | neutral-400 sobre branco | 3,74:1 | 3 | ✅ |
| Borda de campo | neutral-400 sobre fundo | 3,46:1 | 3 | ✅ |
| Anel de foco | amethyst-600 sobre fundo | 9,09:1 | 3 | ✅ |
| Menu: item | night-100 sobre night-900 | 12,29:1 | 4,5 | ✅ |
| Menu: texto secundário | night-200 sobre night-900 | 7,23:1 | 4,5 | ✅ |
| Menu: hover | night-100 sobre night-800 | 10,26:1 | 4,5 | ✅ |
| Menu: item ativo | branco sobre night-700 | 11,06:1 | 4,5 | ✅ |
| Menu: anel de foco | gold-400 sobre night-900 | 8,33:1 | 3 | ✅ |
| Menu: foco no item ativo | gold-400 sobre night-700 | 5,80:1 | 3 | ✅ |
| Dourado na área clara | gold-400 sobre branco | 1,91:1 | 3 | ❌ proibido (regra 7) |
| Borda antiga (v1) | `#e3e1ea` sobre branco | 1,29:1 | 3 | ❌ substituída |

Bordas decorativas (divisórias, contorno de card, `neutral-200`, 1,33:1) não precisam de 3:1: elas não identificam um controle, só organizam o espaço.

### Como conferir sozinha

- **Chrome DevTools:** inspecione um texto; o painel de estilos mostra o contraste ao clicar na amostra de cor.
- **WebAIM Contrast Checker:** cole os dois hex e veja o resultado.
- **Simular daltonismo:** DevTools → menu ⋮ → More tools → Rendering → *Emulate vision deficiencies*. Teste as telas de Aulas e Pagamentos em deuteranopia e protanopia.

## Futuro: modo escuro

Fora do MVP. Como os componentes só usam tokens semânticos, o modo escuro será um bloco `@media (prefers-color-scheme: dark)` redefinindo os valores em `tokens.css`, com a tabela de contraste refeita para os novos pares.
