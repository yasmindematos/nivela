# Cores

## Por que a paleta mudou

A primeira paleta (protótipo v1 e app da semana 1) tinha quatro problemas:

1. **Roxo sobrecarregado.** A cor da marca servia para botão, link, item ativo do menu **e** para o status "Agendada". Status parecia ação.
2. **Duas temperaturas.** Fundo bege quente (`#f7f6f3`) com cinzas arroxeados frios (`#6b6878`).
3. **Campos quase invisíveis.** A borda dos campos tinha contraste 1,29:1 com o branco. A WCAG pede 3:1 para identificar um campo.
4. **Sem escalas.** Cada cor era um valor solto, sem tons claros e escuros planejados, o que leva a "mais um hex" a cada tela nova.

## O racional

- **Índigo é a marca.** Transmite foco e confiança, e conversa com o logo: três degraus que sobem. Mantivemos o tom `#4b3fd1` do v1 (7,17:1 sobre branco) para não perder a identidade, e criamos a escala completa em volta dele.
- **Neutros frios, puxados para o índigo.** Os cinzas têm um toque do mesmo azul-violeta, então fundo, texto e marca parecem da mesma família.
- **Semânticas com papéis fixos.** Verde-azulado para sucesso, vermelho para erro, âmbar para atenção. O verde puxa para o azul para ficar mais distante do vermelho para quem tem deuteranopia (o daltonismo mais comum). Mesmo assim, toda cor de status vem com ícone e texto.

## Escalas (tokens primitivos)

Os primitivos são a paleta crua. **Não use direto nos componentes**: use os tokens semânticos da próxima seção.

### Neutro

| Token | Hex | Uso típico |
|---|---|---|
| `--neutral-0` | `#ffffff` | Superfícies (cards, campos) |
| `--neutral-50` | `#f6f6f9` | Fundo da página |
| `--neutral-100` | `#eeedf3` | Superfície sutil, hover, chip "Agendada" |
| `--neutral-200` | `#e2e0ea` | Bordas decorativas e divisórias |
| `--neutral-300` | `#c9c6d4` | Ícones desativados |
| `--neutral-400` | `#8a8799` | **Borda de campo e de botão secundário** (3:1) |
| `--neutral-500` | `#686579` | Texto secundário (mínimo permitido para texto) |
| `--neutral-700` | `#423f55` | Texto de apoio forte |
| `--neutral-900` | `#1f1d2b` | Texto principal |

### Índigo (marca)

| Token | Hex | Uso típico |
|---|---|---|
| `--indigo-50` | `#f1f0fd` | Nível A1, fundo de destaque suave |
| `--indigo-100` | `#e4e1fb` | Item de menu ativo, nível A2 |
| `--indigo-200` | `#c9c3f6` | Nível B1 |
| `--indigo-300` | `#a49bef` | Nível B2 |
| `--indigo-600` | `#4b3fd1` | **Ação principal**, links, foco, nível C1 |
| `--indigo-700` | `#3a2fb8` | Hover da ação, texto selecionado |
| `--indigo-800` | `#2e2690` | Nível C2 |
| `--indigo-900` | `#231d6b` | Texto sobre os níveis B |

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
| `--color-action` | indigo-600 | Botão primário, links |
| `--color-action-hover` | indigo-700 | Hover do botão primário |
| `--color-on-action` | neutral-0 | Texto sobre a cor de ação |
| `--color-selected-bg` / `--color-selected-text` | indigo-100 / indigo-700 | Item ativo do menu, aba selecionada |
| `--color-focus` | indigo-600 | Anel de foco |
| `--color-success-bg` / `--color-success-text` | `#e3f4ec` / `#0b6b4f` | Realizada, pago, aviso de sucesso |
| `--color-danger-bg` / `--color-danger-text` | `#fdecea` / `#b42318` | Falta, erro de campo, falha |
| `--color-warning-bg` / `--color-warning-border` / `--color-warning-text` / `--color-warning-strong` | `#fdf1dc` / `#f2d6a8` / `#8a4b00` / `#5c3200` | Remarcada, pagamento pendente |

## Regras de uso

1. **Índigo é só para ação e seleção:** botão primário, link, item ativo, foco. As exceções são a marca (o logo e o nome "Nivela") e os selos de nível, que usam a escala do índigo como régua. Nunca para status.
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
6. **Campos ficam sobre branco ou sobre o fundo da página.** Sobre `neutral-100` a borda cai para 3,0:1, no limite.

## Níveis CEFR

O selo de nível usa a escala de índigo, **escurecendo conforme o aluno avança**. Os três grupos do CEFR viram três faixas de claridade: básico (A) claro, independente (B) médio e proficiente (C) escuro. A cor reforça a promessa "Cada aluno, um nível acima", mas o selo sempre mostra o texto do nível, então a cor nunca é a única informação.

| Nível | Grupo CEFR | Fundo | Texto | Contraste |
|---|---|---|---|---|
| A1 | Básico | indigo-50 | indigo-800 | 10,37:1 |
| A2 | Básico | indigo-100 | indigo-800 | 9,17:1 |
| B1 | Independente | indigo-200 | indigo-900 | 8,65:1 |
| B2 | Independente | indigo-300 | indigo-900 | 5,83:1 |
| C1 | Proficiente | indigo-600 | branco | 7,17:1 |
| C2 | Proficiente | indigo-800 | branco | 11,69:1 |

## Tabela de contraste

A WCAG 2.2 AA pede:
- **4,5:1** para texto normal;
- **3:1** para texto grande (24 px, ou 18,66 px em negrito);
- **3:1** para partes de componentes que identificam o controle (borda de campo, anel de foco, ícones que carregam informação).

Todos os pares usados na Nivela, calculados com a fórmula de luminância relativa da WCAG:

| Par | Frente sobre fundo | Contraste | Mínimo | |
|---|---|---|---|---|
| Texto principal | neutral-900 sobre branco | 16,55:1 | 4,5 | ✅ |
| Texto principal | neutral-900 sobre fundo | 15,34:1 | 4,5 | ✅ |
| Texto de apoio | neutral-700 sobre branco | 10,13:1 | 4,5 | ✅ |
| Texto secundário | neutral-500 sobre branco | 5,64:1 | 4,5 | ✅ |
| Texto secundário | neutral-500 sobre fundo | 5,22:1 | 4,5 | ✅ |
| Texto secundário | neutral-500 sobre neutral-100 | 4,84:1 | 4,5 | ✅ |
| Botão primário | branco sobre indigo-600 | 7,17:1 | 4,5 | ✅ |
| Botão primário (hover) | branco sobre indigo-700 | 9,22:1 | 4,5 | ✅ |
| Link | indigo-600 sobre fundo | 6,64:1 | 4,5 | ✅ |
| Menu ativo | indigo-700 sobre indigo-100 | 7,22:1 | 4,5 | ✅ |
| Painel do login | indigo-100 sobre indigo-600 | 5,62:1 | 4,5 | ✅ |
| Realizada | sucesso sobre seu fundo | 5,70:1 | 4,5 | ✅ |
| Falta | erro sobre seu fundo | 5,75:1 | 4,5 | ✅ |
| Remarcada / pendente | atenção sobre seu fundo | 6,09:1 | 4,5 | ✅ |
| Agendada | neutral-700 sobre neutral-100 | 8,70:1 | 4,5 | ✅ |
| Erro de campo | erro sobre branco | 6,57:1 | 4,5 | ✅ |
| Borda de campo | neutral-400 sobre branco | 3,50:1 | 3 | ✅ |
| Borda de campo | neutral-400 sobre fundo | 3,24:1 | 3 | ✅ |
| Anel de foco | indigo-600 sobre fundo | 6,64:1 | 3 | ✅ |
| Borda antiga (v1) | `#e3e1ea` sobre branco | 1,29:1 | 3 | ❌ substituída |

Bordas decorativas (divisórias, contorno de card, `neutral-200`, 1,31:1) não precisam de 3:1: elas não identificam um controle, só organizam o espaço.

### Como conferir sozinha

- **Chrome DevTools:** inspecione um texto; o painel de estilos mostra o contraste ao clicar na amostra de cor.
- **WebAIM Contrast Checker:** cole os dois hex e veja o resultado.
- **Simular daltonismo:** DevTools → menu ⋮ → More tools → Rendering → *Emulate vision deficiencies*. Teste as telas de Aulas e Pagamentos em deuteranopia e protanopia.

## Futuro: modo escuro

Fora do MVP. Como os componentes só usam tokens semânticos, o modo escuro será um bloco `@media (prefers-color-scheme: dark)` redefinindo os valores em `tokens.css`, com a tabela de contraste refeita para os novos pares.
