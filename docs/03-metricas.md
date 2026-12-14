# Métricas de produto

## North Star Metric

> **Aulas fechadas com registro por semana, por professor ativo**

"Fechada com registro" é uma aula marcada como realizada com o conteúdo ou o dever anotado.

Por quê: se a professora fecha as aulas na Nivela, ela largou a planilha **e** o caderno. A métrica captura o valor central (a Nivela faz parte do ciclo de cada aula) e cresce junto com o número de alunos, o que leva ao plano pago.

> Até 2026-12-13, a North Star era "aulas registradas por semana". Ela mudou junto com a revisão [A Nivela no dia a dia](02-prd/prd-dia-a-dia.md): registrar só o status mostra organização da agenda, e fechar com registro mostra que a Nivela entrou na rotina das aulas.

## Métricas de hábito e de entrada

A North Star demora para mudar. Estas métricas mudam rápido e mostram se as funcionalidades do dia a dia funcionam:

| Métrica | Meta hipotética |
|---|---|
| Dias ativos por semana, por professor | 3 ou mais |
| % de aulas fechadas no mesmo dia | 70% |
| Tempo mediano para fechar uma aula | até 30 s |
| % de aulas realizadas com resumo enviado ao aluno | 30% |
| Guarda-corpo: % de fechamentos desfeitos logo depois | abaixo de 5% |

## Funil (framework AARRR)

| Etapa | Pergunta | Métrica | Meta hipotética |
|---|---|---|---|
| **Aquisição** | Chegam? | Visitantes na landing page → cadastros | 5% |
| **Ativação** | Tiveram o "aha"? | % de novos professores que cadastram 3+ alunos **e** fecham 1 aula com registro em 7 dias | 40% |
| **Retenção** | Voltam? | % ativos na semana 4 após o cadastro | 30% |
| **Receita** | Pagam? | % de contas com 6+ alunos que assinam o Pro | 20% |
| **Indicação** | Indicam? | Cadastros vindos de link de indicação | 10% dos novos |

## Evento de ativação ("momento aha")

Professor cadastra **3 alunos** e **fecha 1 aula com registro** (conteúdo ou dever) em até 7 dias. Hipótese: quem chega aqui percebe que a Nivela substitui a planilha e, na aula seguinte, vê o próprio registro voltar como "onde vocês pararam".

## Métricas da Nivela × métricas da professora

Este documento trata das métricas **do produto**: elas dizem se a Nivela funciona. O [Painel do mês](02-prd/prd-painel.md) mostra outra coisa, as métricas **do negócio da professora**: quanto ela recebeu, quantas aulas deu, quantos alunos estão faltando.

Uma métrica aparece nos dois lugares: **aulas com registro**. Para a professora, ela responde "meu diário está em dia?". Para a Nivela, é a North Star. Mostrar o número para ela reforça o hábito que o produto quer criar.

## Plano de eventos (tracking)

Eventos que o produto deve registrar (na semana 7 do roadmap):

| Evento | Quando dispara | Propriedades |
|---|---|---|
| `teacher_signed_up` | Conta criada | origem |
| `student_created` | Aluno cadastrado | total_alunos |
| `lesson_created` | Aula registrada | status |
| `lesson_closed` | Aula fechada (realizada, falta ou remarcada) | status, tem_conteudo, tem_dever, tem_nota_privada, mesmo_dia, segundos_para_fechar |
| `lesson_close_undone` | Clicou em Desfazer logo após fechar | — |
| `message_generated` | Gerou um lembrete ou resumo | tipo, tem_telefone |
| `diary_viewed` | Abriu o diário de um aluno | total_registros |
| `payment_recorded` | Pagamento registrado | valor |
| `my_day_viewed` | Abriu o Meu dia | aulas_hoje, pendencias |
| `dashboard_viewed` | Abriu o Painel do mês | mes_atual (sim/não), alunos_em_atencao |

Sem dados pessoais nos eventos: nada de nome de aluno, conteúdo da aula ou nota privada, só contagens e sim/não.

## Métricas de saúde técnica

- Taxa de erro da API (respostas 5xx) < 1%
- Tempo de resposta p95 < 500 ms
- Cobertura de testes do backend > 70%
