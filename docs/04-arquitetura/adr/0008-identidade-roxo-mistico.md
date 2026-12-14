# ADR-0008: Identidade visual roxo místico

- **Status:** Aceita
- **Data:** 2026-12-13

## Contexto

A revisão de design ([docs/08-design](../../08-design/README.md)) deixou a paleta acessível e coerente, com o índigo `#4b3fd1` como cor de ação. Ao ver o protótipo v3, a dona do produto achou as cores sem graça: o índigo azulado parecia mais um painel administrativo, igual a tantas ferramentas de gestão. Para um produto que fala de evolução ("Cada aluno, um nível acima"), faltava personalidade.

Qualquer nova paleta precisava manter o que a v2 conquistou: contraste WCAG 2.2 AA em todos os pares, status nunca só por cor e uma cor de ação reservada para ação.

## Opções consideradas

1. **Verde escuro:** transmite confiança e calma; mas o status *Realizada* já é verde, e teria que virar azul para não parecer botão, o que quebra a convenção "verde = deu certo".
2. **Lilás:** leve e acolhedor; mas o lilás claro não tem contraste para texto branco, então os botões precisariam de um lilás mais fechado, e a marca ficaria parecida com a v2.
3. **Roxo místico:** ametista profundo para ação, menu lateral roxo-noite e um detalhe dourado; mais marcante e distante das ferramentas genéricas, sem mexer nas cores de status.

As três opções foram desenhadas lado a lado sobre a tela Meu dia, com o contraste calculado.

## Decisão

**Roxo místico.** Ametista `#5a2a8a` como cor de ação, noite `#2b1a3f` no menu lateral e dourado `#d9b86a` só como detalhe sobre a noite. Os valores e a tabela de contraste completa estão em [cores.md](../../08-design/cores.md).

Duas regras novas acompanham a decisão:

- **Dourado só sobre a noite.** Sobre branco ele tem 1,91:1; nunca vira texto, borda ou fundo na área clara.
- **O foco muda com o fundo.** Anel ametista no conteúdo claro e dourado no menu escuro, porque o ametista some sobre a noite.

## Consequências

- ➕ Contraste melhor que o da v2: o botão primário foi de 7,17:1 para 9,85:1.
- ➕ A troca provou o valor do [ADR-0005](0005-design-tokens-css.md): só os primitivos em `tokens.css` mudaram; nenhum componente foi reescrito.
- ➕ As cores de status ficaram iguais, então nenhuma regra de acessibilidade precisou ser refeita.
- ➖ O menu escuro cria um segundo contexto de cor, com tokens próprios (`--color-nav-*`). Todo componente novo dentro do menu precisa ser conferido sobre a noite.
- ➖ O roxo profundo é uma escolha de personalidade: vale observar nos testes com professores se ele passa "místico" ou "pesado".
