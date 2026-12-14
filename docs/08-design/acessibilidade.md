# Acessibilidade

## Meta

**WCAG 2.2, nível AA**, em todas as telas. O [PRD](../02-prd/prd-mvp.md) pedia "contraste AA e navegação por teclado nos formulários"; agora a meta é a norma inteira no nível AA.

Por quê:
- **Pessoas.** Professores com baixa visão, daltonismo, tremor nas mãos ou que usam leitor de tela. E todo mundo, às vezes: no celular, no sol, com pressa, entre uma aula e outra.
- **Lei.** A Lei Brasileira de Inclusão (Lei 13.146/2015, art. 63) torna obrigatória a acessibilidade nos sites de empresas com sede ou representação no Brasil.
- **Custo.** Acessibilidade desde o primeiro componente é barata. Depois que o app está pronto, vira retrabalho.

## Checklist WCAG 2.2 AA aplicado à Nivela

Legenda: ✅ atende · 🟡 parcial · ❌ não atende · — ainda não se aplica.

"App" é o frontend atual (semana 1, com os tokens novos). "Protótipo" é o [protótipo v2](../07-prototipo.md).

### Perceptível

| Critério | Na Nivela, significa | App | Protótipo |
|---|---|---|---|
| 1.1.1 Conteúdo não textual | Ícones ao lado de texto com `aria-hidden`; botão só com ícone com `aria-label` | — | ✅ |
| 1.3.1 Informações e relações | Rótulos ligados aos campos, tabelas com `th`, títulos em ordem, regiões `nav` e `main` | ✅ | ✅ |
| 1.3.5 Identificar o propósito da entrada | `autocomplete` em nome, e-mail e senha | — | ✅ |
| 1.4.1 Uso de cor | Status e níveis com texto e ícone, além da cor | ✅ | ✅ |
| 1.4.3 Contraste mínimo | Texto com 4,5:1 ou mais ([tabela](cores.md#tabela-de-contraste)) | ✅ | ✅ |
| 1.4.4 Redimensionar texto | Tela utilizável com zoom de 200% | ✅ | ✅ |
| 1.4.10 Refluxo | Nada some e não há rolagem lateral da página em 320 px de largura; tabelas rolam dentro do card | ✅ | ✅ |
| 1.4.11 Contraste não textual | Borda de campo, anel de foco e ícones com 3:1 ou mais | ✅ (era ❌) | ✅ |
| 1.4.12 Espaçamento de texto | Nenhum bloco de texto com altura fixa | ✅ | ✅ |
| 1.4.13 Conteúdo em foco ou hover | Sem tooltips por enquanto | — | — |

### Operável

| Critério | Na Nivela, significa | App | Protótipo |
|---|---|---|---|
| 2.1.1 Teclado | Tudo funciona com Tab, Enter, Espaço e setas; só elementos nativos | ✅ | ✅ |
| 2.2.1 Tempo ajustável | Avisos não somem sozinhos | ✅ | ✅ |
| 2.4.1 Ignorar blocos | Link "Pular para o conteúdo" antes do menu | — (sem menu ainda) | ✅ |
| 2.4.2 Título da página | `<title>` próprio por tela ("Alunos · Nivela") | 🟡 (um título só) | ✅ |
| 2.4.3 Ordem do foco | O Tab segue a ordem visual | ✅ | ✅ |
| 2.4.6 Cabeçalhos e rótulos | Títulos e rótulos descrevem o conteúdo | ✅ | ✅ |
| 2.4.7 Foco visível | Anel de 2 px em todo elemento focável: ametista no conteúdo, dourado no menu escuro | ✅ | ✅ |
| 2.4.11 Foco não encoberto | Nada fixo cobre o elemento em foco (atenção à barra inferior no celular) | ✅ | ✅ |
| 2.5.3 Rótulo no nome | O nome acessível contém o texto visível | ✅ | ✅ |
| 2.5.7 Movimentos de arrastar | Nenhuma ação depende de arrastar | ✅ | ✅ |
| 2.5.8 Tamanho do alvo | 24 px pela norma; 44 px pela nossa regra | ✅ | ✅ |

### Compreensível

| Critério | Na Nivela, significa | App | Protótipo |
|---|---|---|---|
| 3.1.1 Idioma da página | `lang="pt-BR"` | ✅ | ✅ |
| 3.2.2 Ao inserir dados | Trocar um seletor não muda de tela sozinho | ✅ | ✅ |
| 3.3.1 Identificação do erro | O erro diz o que está errado, em texto | ✅ (era ❌) | ✅ |
| 3.3.2 Rótulos ou instruções | "(obrigatório)" por extenso; regra da senha visível antes de errar | ✅ (era 🟡) | ✅ |
| 3.3.7 Entrada redundante | Não pedir de novo o que já sabemos (valor do pagamento pré-preenchido) | — | ✅ |
| 3.3.8 Autenticação acessível | Login aceita colar a senha e gerenciador de senhas; nada de quebra-cabeça | — (semana 3) | ✅ |

### Robusto

| Critério | Na Nivela, significa | App | Protótipo |
|---|---|---|---|
| 4.1.2 Nome, função, valor | Elementos nativos; `aria-pressed` nas abas, `aria-current` no menu | ✅ | ✅ |
| 4.1.3 Mensagens de status | Avisos com `role="status"` ou `role="alert"`; "Carregando…" anunciado | ✅ (era 🟡) | ✅ |

O que mudou no app nesta revisão: borda de campo com 3,5:1, mensagem de erro para nome vazio, "(obrigatório)" por extenso, "Carregando…" anunciado e o nível como selo.

## Como testar

Ferramentas automáticas pegam só uma parte dos problemas. O resto é manual, e leva 10 minutos por tela.

1. **Teclado:** desconecte o mouse. Use Tab e Shift+Tab, Enter e Espaço. Dá para fazer tudo? O foco está sempre visível?
2. **Leitor de tela:** [NVDA](https://www.nvaccess.org/) (Windows, gratuito) com Chrome. Cadastre um aluno de olhos fechados. Os erros e avisos são lidos?
3. **Zoom e celular:** zoom de 200% no navegador; DevTools com 320 px de largura. Nada some, e a página não rola para o lado?
4. **Contraste e daltonismo:** DevTools → Rendering → *Emulate vision deficiencies*. Os status continuam distinguíveis?
5. **Automático:** Lighthouse (aba do Chrome DevTools) e a extensão axe DevTools. Zero erros é o mínimo, não a meta.

## Definição de pronto (acessibilidade)

Todo Pull Request que mexe em tela só é aprovado se:

- [ ] Funciona só com teclado, com foco visível.
- [ ] Todo campo tem rótulo visível e mensagem de erro em texto.
- [ ] Nenhuma informação depende só de cor.
- [ ] Usa só tokens de `tokens.css` (o contraste já vem garantido).
- [ ] Avisos novos têm `role="status"` ou `role="alert"`.
- [ ] Lighthouse de acessibilidade sem erros na tela alterada.
