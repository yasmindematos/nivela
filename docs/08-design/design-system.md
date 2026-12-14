# Design system

Um design system é o conjunto de **decisões reutilizáveis** de interface: cores, tipografia, espaçamento e componentes, com regras de quando usar cada um. Ele existe para que a tela 20 seja tão consistente quanto a tela 1, sem redecidir tudo a cada vez.

## As três camadas

```
Primitivos        →   Semânticos              →   Componentes
--amethyst-600        --color-action              .btn-primary
#5a2a8a               "cor de ação"               "botão principal"
```

- **Primitivos:** a paleta crua (`--amethyst-600`, `--space-4`). Nunca usados direto num componente.
- **Semânticos:** o papel da decisão (`--color-action`, `--color-text-muted`). É o que o código usa.
- **Componentes:** peças da interface montadas com tokens semânticos.

Por que três camadas? Se a marca trocar de cor, muda **uma linha** (o semântico `--color-action` passa a apontar para outro primitivo) e todos os botões acompanham. Foi exatamente o que aconteceu na troca do índigo pelo ametista ([ADR-0008](../04-arquitetura/adr/0008-identidade-roxo-mistico.md)): nenhum componente mudou, só os valores em `tokens.css`. A decisão está registrada no [ADR-0005](../04-arquitetura/adr/0005-design-tokens-css.md).

Tokens no código: [`frontend/src/styles/tokens.css`](../../frontend/src/styles/tokens.css). Cores: [cores.md](cores.md).

## Fundamentos

### Tipografia

**Fonte: Inter**, com `system-ui` como reserva. Ela foi desenhada para telas, tem acentos bem resolvidos para o português e números tabulares, que alinham valores em colunas.

| Token | Tamanho / altura da linha | Peso | Uso |
|---|---|---|---|
| `--text-xs` | 12 / 16 px | 600 | Cabeçalho de tabela (caixa alta), selos |
| `--text-sm` | 14 / 20 px | 400–600 | Rótulos, legendas, metadados |
| `--text-md` | **16 / 24 px** | 400 | **Corpo do texto e todos os campos** |
| `--text-lg` | 18 / 28 px | 700 | Título de card |
| `--text-xl` | 24 / 32 px | 700 | Título de seção grande |
| `--text-2xl` | 32 / 40 px | 700 | Título da tela (`h1`) |
| `--text-3xl` | 48 / 52 px | 700 | Chamada da tela de entrada |

Regras:
- **Campos sempre com 16 px ou mais.** Abaixo disso, o Safari do iPhone dá zoom na página ao tocar no campo.
- **Números com `font-variant-numeric: tabular-nums`** em valores, horários e tabelas, para os dígitos alinharem.
- Um `h1` por tela, títulos em ordem (`h1` → `h2` → `h3`), sem pular nível.
- Títulos com `letter-spacing` levemente negativo (−0,02 em); texto corrido sem ajuste.

> A Inter ainda não é carregada no app: ele usa a fonte do sistema como reserva. Na semana 6 vamos hospedar a fonte junto do app (pacote `@fontsource-variable/inter`) em vez de usar o Google Fonts, para não enviar o IP dos usuários a terceiros (LGPD).

### Espaçamento

Base de 4 px. Use só estes valores para margens, paddings e gaps.

| Token | Valor | Uso típico |
|---|---|---|
| `--space-1` | 4 px | Entre ícone e texto pequeno |
| `--space-2` | 8 px | Entre itens de um grupo |
| `--space-3` | 12 px | Padding de chip, gap de formulário |
| `--space-4` | 16 px | Gap entre cards |
| `--space-5` | 20 px | Padding de card |
| `--space-6` | 24 px | Gap entre seções |
| `--space-8` | 32 px | Padding da página no celular |
| `--space-10` | 40 px | Padding do topo da página |
| `--space-12` | 48 px | Padding lateral da página no computador |

### Raios

| Token | Valor | Uso |
|---|---|---|
| `--radius-sm` | 6 px | Selos de nível |
| `--radius-md` | 8 px | Campos, itens de menu |
| `--radius-lg` | 10 px | Botões, avisos |
| `--radius-xl` | 14 px | Cards |
| `--radius-pill` | 999 px | Chips de status |

### Elevação

Bordas em vez de sombras: cards e tabelas têm contorno `--color-border`. Sombra (`--shadow-floating`) só para o que flutua sobre o conteúdo, como menus abertos e avisos flutuantes.

### Ícones

- Traço (contorno) de 1,8 a 2,2 px, cantos arredondados, `stroke="currentColor"` para herdar a cor do texto.
- 20 px no menu, 18 px em botões, 14 px em chips.
- Ícone ao lado de texto é decorativo: `aria-hidden="true"`.
- Botão só com ícone precisa de `aria-label` (ex.: `aria-label="Mostrar senha"`).

### Movimento

- Transições de 150 ms com `ease-out` (`--duration-fast`, `--ease-out`), só em cor e opacidade.
- Com `prefers-reduced-motion: reduce`, nenhuma animação.

### Alvo de toque

**Mínimo de 44 × 44 px** (`--target-min`) para botões, itens de menu e seletores. A WCAG 2.2 AA pede 24 px; usamos 44 px porque a professora usa o app no celular, com pressa.

## Componentes

Cada componente lista variantes, estados e as regras de acessibilidade que vêm junto: a acessibilidade faz parte do componente, não de uma etapa separada.

### 1. Botão

| Variante | Visual | Quando usar |
|---|---|---|
| Primário | Fundo ametista, texto branco | A ação principal da área. **Só um por área** |
| Secundário | Fundo branco, borda `--color-border-field`, texto escuro | Ações alternativas: Cancelar, Editar |
| Terciário | Só texto ametista, sem borda | Ações em linha de tabela: Arquivar, Registrar |

Estados: normal, hover (fundo mais escuro), foco (anel ametista de 2 px com 2 px de afastamento), carregando ("Salvando…" com `aria-busy="true"`).

Regras:
- `<button>` para ações, `<a href>` para navegação. Nunca `div` clicável.
- Texto do botão = verbo e objeto ("Salvar aluno").
- **Evite botão desativado.** Ele não explica o que falta. Deixe clicar e mostre o erro junto do campo.
- Altura mínima de 44 px.

### 2. Campo de texto

Anatomia: **rótulo** (sempre visível, acima) → **campo** → **dica** (opcional) → **erro** (quando houver).

```html
<label for="nome">Nome (obrigatório)</label>
<input id="nome" aria-invalid="true" aria-describedby="nome-erro" autocomplete="name">
<p id="nome-erro">Informe o nome do aluno.</p>
```

Regras:
- Placeholder é exemplo, nunca rótulo.
- Como quase todos os campos são opcionais, marcamos o único obrigatório com "(obrigatório)" por extenso, em vez de asteriscos.
- Erro: texto vermelho junto do campo, `aria-invalid="true"` no campo e `aria-describedby` apontando para a mensagem.
- `autocomplete` em nome, e-mail, telefone e senha (WCAG 1.3.5).
- Borda `--color-border-field`, fonte de 16 px, altura mínima de 44 px.

### 3. Seleção (select)

Use o `<select>` nativo: funciona melhor no celular e com leitores de tela do que menus feitos à mão. A seta precisa ficar visível. Opção vazia com texto claro ("Não informado").

### 4. Busca

Rótulo visível ("Buscar aluno"), ícone de lupa decorativo, e o número de resultados num elemento `aria-live="polite"`, para quem usa leitor de tela saber que a lista mudou.

### 5. Chip de status

| Status | Fundo / texto | Ícone |
|---|---|---|
| Agendada | `--color-surface-subtle` / `--color-text-secondary` | Relógio |
| Realizada | `--color-success-bg` / `--color-success-text` | Visto |
| Falta | `--color-danger-bg` / `--color-danger-text` | X |
| Remarcada | `--color-warning-bg` / `--color-warning-text` | Setas em círculo |
| Para fechar | `--color-warning-bg` / `--color-warning-text` | Círculo com ! |

*Para fechar* é calculado na tela (aula agendada que já terminou), não vem do banco. Divide a cor com *Remarcada* porque os dois pedem atenção; o ícone e o texto os separam.

Quando o status pode ser trocado, o chip vira um **chip-seletor**: um `<select>` nativo com a aparência do chip, seta visível, 44 px de altura e `aria-label` com o contexto ("Status da aula de Ana Souza às 14:00").

### 6. Selo de nível

Seis variantes, de A1 a C2, com a escala de ametista descrita em [cores](cores.md#níveis-cefr). Texto do nível sempre visível. Raio `--radius-sm`, fonte de 13 px em negrito.

### 7. Card e card de métrica

- **Card:** fundo `--color-surface`, borda `--color-border`, raio `--radius-xl`, padding `--space-5`.
- **Card de métrica:** rótulo em cima (14 px, `--color-text-muted`), número grande (36 px, tabular) e uma linha de contexto ("9 de 12 alunos já pagaram").
- **Variante atenção:** fundo e borda âmbar, para o que pede ação (pagamentos pendentes).

### 8. Tabela

- `<table>` de verdade, com `<th scope="col">` nos cabeçalhos e `<th scope="row">` na célula que nomeia a linha (o nome do aluno).
- Cabeçalho em caixa alta, 12 px, `--color-text-muted`.
- Valores alinhados à direita, com números tabulares. Ações na última coluna, à direita.
- No celular, a tabela rola na horizontal dentro do card.

### 9. Menu de navegação

- Computador: menu lateral **noite** (`--color-nav-bg`) com a marca em dourado, 5 itens (Meu dia, Alunos, Aulas, Pagamentos, Painel) e o perfil no rodapé.
- Item ativo: fundo `--color-nav-selected-bg`, texto branco e ícone dourado. Hover: `--color-nav-hover-bg`.
- Foco no menu: anel **dourado** (`--color-nav-focus`), porque o anel ametista do conteúdo some sobre a noite.
- Celular: barra inferior com os mesmos 5 itens ([UX](ux.md#celular-primeiro-para-as-tarefas-curtas)).
- Item da tela atual com `aria-current="page"` e cores de seleção.
- Primeiro elemento da página: o link **Pular para o conteúdo**, visível ao receber foco (WCAG 2.4.1).

### 10. Aviso (feedback)

| Tipo | Papel ARIA | Exemplo |
|---|---|---|
| Sucesso / informação | `role="status"` | "Pagamento registrado: Carla Mendes, R$ 280. **Desfazer**" |
| Erro | `role="alert"` | "Não foi possível salvar. Verifique sua conexão e tente de novo." |

- **Não some sozinho.** Fica até a próxima ação, para dar tempo de ler e de clicar em Desfazer (WCAG 2.2.1).
- Ação reversível mostra **Desfazer**; não pedimos "Tem certeza?" antes.

### 11. Estado vazio

Explica o que a tela mostra quando houver dados e oferece **uma** ação: "Nenhum aluno ainda. Cadastre o primeiro acima." No painel do primeiro acesso, vira o checklist de [primeiros passos](ux.md#primeiro-acesso-onboarding).

### 12. Carregando

Texto específico ("Carregando alunos…") num elemento com `role="status"`, para ser anunciado. Quando as telas ficarem mais pesadas, trocar por *skeleton* (blocos cinza no formato do conteúdo).

### 13. Gráficos e números

Usados no [Painel do mês](../02-prd/prd-painel.md). A regra geral: o dado é a única coisa que pode chamar atenção; grade, eixos e rótulos ficam discretos.

| Peça | Regra |
|---|---|
| **Número principal** | Um por tela, 48 px, na mesma fonte Inter (nunca uma fonte decorativa). Vem com o contexto ao lado ("de R$ 3.480 previstos") |
| **Cartão de número** | Rótulo, valor e, quando houver, a comparação com um período nomeado ("+4 que outubro"). A comparação fica em texto secundário, sem verde ou vermelho: nem sempre "subir" é bom |
| **Barra de progresso** | Preenchimento `--amethyst-600` sobre trilho `--amethyst-100`, a mesma família de cor |
| **Colunas e barras** | No máximo 24 px de espessura, cantos de 4 px só na ponta e quadrados na base. Segmentos empilhados separados por 2 px de espaço, nunca por contorno |
| **Cor por função** | Magnitude: uma cor só (ametista). Destaque: o mês escolhido em `--amethyst-600`, os outros em `--amethyst-300`. Status da aula: verde, vermelho e âmbar dos status, testados para daltonismo, sempre com legenda de ícone e nome |
| **Rótulos** | Valor só nos pontos importantes (o mês escolhido, o maior). O resto fica no tooltip e na tabela. Texto nunca na cor da série: usa os tokens de texto |
| **Grade e eixos** | Linha de 1 px contínua em `--color-border`. Nunca tracejada, nunca dois eixos verticais |
| **Interação** | Cada coluna mostra o valor ao passar o mouse **e** ao receber foco do teclado |
| **Acessibilidade** | Cada gráfico tem um nome acessível com o resumo (`role="img"` e `aria-label`) e o botão **Ver como tabela**, com os mesmos números |

O que não usamos: pizza e rosca (barras alinhadas comparam melhor), dois eixos verticais no mesmo gráfico, cor nova gerada para "mais uma série".

## Como contribuir com o design system

1. Precisa de algo novo? Veja primeiro se um componente existente resolve.
2. Não resolve? Desenhe no protótipo, documente aqui (variantes, estados, acessibilidade) e crie os tokens que faltarem em `tokens.css`.
3. Só então implemente na tela.
