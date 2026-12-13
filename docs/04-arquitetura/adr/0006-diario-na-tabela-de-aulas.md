# ADR-0006: Diário de aula em colunas da própria tabela de aulas

- **Status:** Aceita
- **Data:** 2026-12-13

## Contexto

[A Nivela no dia a dia](../../02-prd/prd-dia-a-dia.md) criou o **fechamento da aula**. Ao fechar, a professora registra o status, o que foi trabalhado, o dever de casa e uma nota privada. Esse registro alimenta três telas: o "onde vocês pararam" do Meu dia, o diário do aluno e o resumo enviado pelo WhatsApp.

Precisamos decidir onde esses dados ficam no banco.

## Opções consideradas

1. **Colunas na tabela `lesson`** (`content`, `homework`, `private_note`, `closed_at`): uma aula tem no máximo um registro, então ele vira parte da aula. As consultas ficam simples, sem *join*. A tabela fica um pouco mais larga.
2. **Tabela `lesson_record` separada, ligada 1:1 à aula:** separa agenda de diário e permite permissões diferentes no futuro. Mas toda tela precisa juntar as duas tabelas, e "aula sem registro" vira um caso a mais para tratar.
3. **Tabela genérica de anotações** (`note`, ligada a aula, aluno ou pagamento): flexível, com várias notas por aula. Mas é complexa demais para o MVP, e a regra "a nota privada nunca vai na mensagem" fica mais difícil de garantir.

## Decisão

**Opção 1: colunas na tabela `lesson`.**

- `status`: `scheduled` (padrão), `done`, `missed` ou `rescheduled`.
- `content` (o que trabalhamos), `homework` (dever) e `private_note` (só a professora vê): opcionais. Texto só com espaços vira vazio (`null`).
- `closed_at`: quando a aula foi fechada. Serve para a métrica "% de aulas fechadas no mesmo dia" e para mostrar o diário.
- **Fechar** é uma ação própria, `PATCH /lessons/{id}/close`, e não um `PATCH` genérico. A ação tem regras (*agendada* não fecha a aula), e um endpoint com nome de ação deixa essas regras num lugar só.

**Horário local, sem fuso.** `starts_at` e `closed_at` guardam a hora como a professora vê no relógio ("14:00"), com o tipo `NaiveDatetime` do Pydantic. Um horário enviado com fuso (`...Z` ou `-03:00`) é recusado com erro 422, em vez de ser convertido em silêncio. Já o `created_at`, que é só um carimbo técnico, continua em UTC. O "agora" da API vem de uma dependência (`get_now`, em `app/clock.py`) que os testes substituem por uma data fixa.

## Consequências

- ➕ "Onde vocês pararam" é uma consulta só: a última aula realizada do aluno, antes da aula atual.
- ➕ A regra de privacidade fica simples: a nota privada está numa coluna com nome claro, e a função que monta as mensagens nem recebe esse campo.
- ➕ Os testes de data não dependem do dia em que rodam, graças ao relógio injetável.
- ➖ Se no futuro uma aula precisar de várias anotações ou anexos (foto do quadro, áudio), teremos que migrar para a opção 2 ou 3.
- ➖ Sem fuso, uma professora que dá aula para alunos em outro país precisa pensar no horário dela. Suficiente para o público do MVP, que trabalha num fuso só; revisitar se o público mudar.
