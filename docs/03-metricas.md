# Métricas de produto

## North Star Metric

> **Aulas registradas por semana por professor ativo**

Por quê: se o professor registra aulas na Nivela, ele largou a planilha. Essa métrica captura o valor central (organização) e cresce junto com o número de alunos (o que leva ao plano pago).

## Funil (framework AARRR)

| Etapa | Pergunta | Métrica | Meta hipotética |
|---|---|---|---|
| **Aquisição** | Chegam? | Visitantes na landing page → cadastros | 5% |
| **Ativação** | Tiveram o "aha"? | % de novos professores que cadastram 3+ alunos **e** 1 aula em 7 dias | 40% |
| **Retenção** | Voltam? | % ativos na semana 4 após o cadastro | 30% |
| **Receita** | Pagam? | % de contas com 6+ alunos que assinam o Pro | 20% |
| **Indicação** | Indicam? | Cadastros vindos de link de indicação | 10% dos novos |

## Evento de ativação ("momento aha")

Professor cadastra **3 alunos** e registra **1 aula** em até 7 dias. Hipótese: quem chega aqui percebe que a Nivela substitui a planilha.

## Plano de eventos (tracking)

Eventos que o produto deve registrar (na semana 7 do roadmap):

| Evento | Quando dispara | Propriedades |
|---|---|---|
| `teacher_signed_up` | Conta criada | origem |
| `student_created` | Aluno cadastrado | total_alunos |
| `lesson_created` | Aula registrada | status |
| `lesson_status_changed` | Aula marcada como realizada/falta | status_novo |
| `payment_recorded` | Pagamento registrado | valor |
| `dashboard_viewed` | Abriu o painel | — |

## Métricas de saúde técnica

- Taxa de erro da API (respostas 5xx) < 1%
- Tempo de resposta p95 < 500 ms
- Cobertura de testes do backend > 70%
