# ADR-0005: Design tokens em variáveis CSS, sem biblioteca de componentes

- **Status:** Aceita
- **Data:** 2026-12-13

## Contexto

A revisão de UX e acessibilidade ([docs/08-design](../../08-design/README.md)) criou um design system: escalas de cor, tipografia, espaçamento e 12 componentes. Precisamos decidir como ele vive no código, de um jeito que:

- garanta que o app use **exatamente** as cores com contraste verificado;
- seja simples para quem está aprendendo CSS e React;
- não prenda o projeto a uma ferramenta difícil de trocar.

## Opções consideradas

1. **Biblioteca de componentes pronta (MUI, Chakra UI):** muitos componentes acessíveis prontos; mas traz o visual e as decisões dela, é pesada, e esconde o CSS que queremos aprender.
2. **Tailwind CSS:** muito produtivo e popular; mas são muitas classes novas para aprender junto com React, e o markup fica poluído para quem está começando.
3. **CSS-in-JS (styled-components):** estilos junto do componente; mas adiciona dependência e custo de execução no navegador.
4. **Variáveis CSS nativas (custom properties) num arquivo de tokens:** zero dependência e CSS puro; os tokens ficam com o mesmo nome no código e na documentação.

## Decisão

**Variáveis CSS nativas em `frontend/src/styles/tokens.css`, em duas camadas:**

- **primitivos** (`--amethyst-600`, `--space-4`): a paleta crua;
- **semânticos** (`--color-action`, `--color-text-muted`): o papel de cada decisão, que é o que os componentes usam.

Os componentes são classes CSS simples em `index.css` (`.btn`, `.field`, `.level`) usadas pelos componentes React.

## Consequências

- ➕ Nenhuma dependência nova; funciona em qualquer navegador moderno.
- ➕ A documentação e o código usam os mesmos nomes: o que está em [cores.md](../../08-design/cores.md) é o que está no CSS.
- ➕ Um modo escuro no futuro só redefine os semânticos.
- ➖ Os componentes acessíveis complexos (diálogo, menu suspenso) teremos que construir nós mesmos, com cuidado. Se o MVP precisar deles, reavaliar uma biblioteca sem estilo, como Radix UI.
- ➖ Nada impede alguém de escrever um hex solto no CSS: a regra "só tokens" depende de revisão no Pull Request.
