# PRD: Painel do mês

| | |
|---|---|
| **Autora** | Yasmin de Matos (Product Engineer) |
| **Status** | Em construção: API de aulas e alunos pronta; receita na semana 5; tela na semana 6 |
| **Épico** | E8, complemento do [PRD do MVP](prd-mvp.md) |
| **Protótipo** | Tela **7 · Painel do mês** ([como navegar](../07-prototipo.md)) |

## Resumo

O [Meu dia](prd-dia-a-dia.md#e5-meu-dia) responde "o que eu faço hoje?". O **Painel** responde "como vai o meu trabalho?". Ele mostra quanto entrou no mês, quantas aulas foram dadas, quantas faltas houve, quantas aulas ficaram registradas no diário e quais alunos pedem atenção.

É a tela da sexta-feira à tarde e do fim do mês. O Meu dia é a tela de todo dia.

## 1. Problema

Hoje a professora autônoma ([persona Camila](../01-discovery/personas.md)) só sabe como vai o mês quando soma a planilha. As perguntas que ela faz:

| Pergunta | Onde ela procura hoje |
|---|---|
| "Quanto eu já recebi e quanto falta entrar?" | Extrato do banco + planilha |
| "Dei mais ou menos aulas que no mês passado?" | Agenda do celular, contando na mão |
| "Meus alunos estão faltando muito?" | Memória |
| "Tem aluno sumindo?" | Percebe tarde, quando ele já desistiu |

A última pergunta é a mais cara: um aluno que some é uma mensalidade a menos. Perceber cedo dá tempo de mandar uma mensagem.

## 2. Job to be done

> Quando chega o fim da semana ou do mês, quero ver numa tela só como está o meu trabalho, para decidir se preciso cobrar alguém, abrir horário para alunos novos ou falar com um aluno que está sumindo.

## 3. O que o painel mostra

O painel tem duas partes. A diferença entre elas é a regra mais importante da tela:

| Parte | Muda com o filtro de mês? | Conteúdo |
|---|---|---|
| **Seus alunos hoje** | Não. É sempre a situação de hoje | Quem pede atenção; alunos ativos por nível |
| **O mês** | Sim. O filtro fica no topo desta parte e vale para tudo abaixo dele | Recebido (número principal), aulas dadas, taxa de faltas, aulas com registro, aulas por semana, receita dos últimos 6 meses |

Por que separar? "Quem está sumindo" só faz sentido hoje: ver quem estava sumindo em agosto não ajuda ninguém. Já "quantas aulas dei" só faz sentido dentro de um período.

## 4. Definição das métricas

Cada número da tela tem uma fórmula escrita. Sem isso, o mesmo número pode ser calculado de dois jeitos em dois lugares.

| Métrica | Fórmula | Observação |
|---|---|---|
| **Recebido no mês** | Soma dos pagamentos registrados com data no mês | Semana 5. É o número principal da tela |
| **Previsto no mês** | Recebido + último valor pago por cada aluno ativo que ainda não pagou o mês | Usa a mesma sugestão de valor da tela de Pagamentos |
| **Aulas dadas** | Aulas do mês com status *realizada* | |
| **Taxa de faltas** | faltas ÷ (realizadas + faltas) | *Remarcada* não entra: a aula acontece em outro dia. Sem aulas, não há taxa (a tela mostra "—") |
| **Aulas com registro** | Realizadas com conteúdo **ou** dever anotado ÷ realizadas | É a [North Star](../03-metricas.md#north-star-metric) vista pela professora |
| **Para fechar** | Aulas do mês que já terminaram e continuam *agendadas* | Leva para o Meu dia |
| **Aulas por semana** | Realizadas, faltas e remarcadas por semana (segunda a domingo, cortada no começo e no fim do mês) | |
| **Alunos ativos** | Alunos não arquivados | Sempre hoje |
| **Pede atenção** | Aluno ativo que faltou nas **2 últimas aulas seguidas**, ou cuja última aula realizada foi há **14 dias ou mais** sem nenhuma aula agendada | Sempre hoje. Remarcada não conta nem quebra a sequência de faltas. Aluno que nunca teve aula não entra: é novo, não está sumindo |

Os limites (2 faltas, 14 dias) são um palpite inicial. Eles ficam como constantes no código (`MISSED_IN_A_ROW` e `DAYS_WITHOUT_LESSON`) para ajustar depois de ouvir as professoras.

### Métricas da professora × métricas do produto

O painel mostra as métricas **do negócio da professora**. As [métricas da Nivela](../03-metricas.md) são outra coisa: medem se o produto funciona (ativação, retenção, North Star).

Uma métrica aparece nos dois lugares: **aulas com registro**. Para a professora, ela responde "meu diário está em dia?". Para a Nivela, é a North Star. Mostrar esse número a ela incentiva o hábito que o produto quer criar, sem precisar de notificação ou insistência.

## 5. User stories

### E8: Painel do mês (Should)

**US-18: ver o mês de relance.** Como professora, quero ver quanto recebi, quantas aulas dei e minha taxa de faltas no mês, para saber como está meu trabalho sem somar planilha.
- [ ] Um número principal: o recebido no mês, com uma barra mostrando quanto representa do previsto
- [ ] Ao lado: aulas dadas, taxa de faltas e aulas com registro
- [ ] Num mês que já terminou, cada número vem comparado ao mês anterior. No mês atual, a tela diz "até hoje" e não compara: um mês pela metade sempre perderia para um mês inteiro
- [ ] Mês sem aulas mostra "—" na taxa, nunca "0%" nem erro

**US-19: comparar meses.** Como professora, quero escolher o mês, para comparar com o anterior.
- [ ] Filtro de mês numa linha só, no topo da parte "O mês"
- [ ] Trocar o mês atualiza todos os números e gráficos dessa parte, e nada da parte "Seus alunos hoje"

**US-20: ver a evolução.** Como professora, quero ver as aulas por semana e a receita dos últimos 6 meses, para perceber se estou crescendo.
- [ ] Aulas por semana em colunas empilhadas: realizadas, faltas e remarcadas, com legenda (cor, ícone e nome)
- [ ] Receita dos últimos 6 meses em colunas de uma cor só, com o mês escolhido em destaque
- [ ] Cada gráfico tem **Ver como tabela**, com os mesmos números

**US-21: perceber quem está sumindo.** Como professora, quero ver quais alunos pedem atenção, para mandar uma mensagem antes que eles desistam.
- [ ] Lista com o motivo de cada aluno ("2 faltas seguidas", "Sem aula há 20 dias")
- [ ] Cada aluno tem atalho para a ficha e para uma mensagem no WhatsApp ([ADR-0007](../04-arquitetura/adr/0007-mensagens-por-link-do-whatsapp.md))
- [ ] Sem ninguém na lista, a tela diz "Nenhum aluno pede atenção agora"

## 6. Fora do escopo

- **Exportar relatório em PDF ou planilha.** Fica para o backlog, se as professoras pedirem.
- **Metas** ("quero dar 100 aulas no mês"). Interessante, mas é um segundo passo.
- **Evolução de nível dos alunos ao longo do tempo.** Precisa guardar o histórico de níveis, que já está no backlog.
- **Gráfico de pizza ou rosca.** Para comparar partes, barras alinhadas leem melhor ([design system](../08-design/design-system.md#13-gráficos-e-números)).

## 7. Como validar

- No teste de usabilidade, pedir: "Descubra quantas faltas houve em novembro" e "Quem você chamaria esta semana?". A professora deve responder em até 20 segundos, sem ajuda.
- Depois do lançamento: quantas professoras ativas abrem o Painel pelo menos uma vez por mês (evento `dashboard_viewed`). Se for menos de 30%, o painel não está respondendo uma pergunta importante.

## 8. Riscos

| Risco | Mitigação |
|---|---|
| Virar painel de vaidade: números bonitos que não mudam nenhuma decisão | Cada bloco leva a uma ação: cobrar (Pagamentos), fechar aula (Meu dia), chamar aluno (WhatsApp) |
| Comparar um mês em andamento com um mês fechado e assustar a professora ("dei menos aulas!") | O mês atual mostra "até hoje, 14/12" e não tem comparação; só meses fechados são comparados |
| A lista de atenção acusar um aluno que só viajou | O texto descreve o fato ("Sem aula há 20 dias"), não julga ("aluno em risco") |
| Taxa de faltas alta deixar a professora culpada | A taxa vem com o número absoluto ao lado ("3 faltas") e sem cor de erro |

## 9. Onde está no código

| Endpoint | Para quê |
|---|---|
| `GET /dashboard?month=AAAA-MM` | Resumo do mês (aulas e semanas) e a situação de hoje (alunos e atenção). Sem `month`, usa o mês atual |

Código: `backend/app/routers/dashboard.py`. Testes: `backend/tests/test_dashboard.py`. A receita entra quando os pagamentos existirem (semana 5).
