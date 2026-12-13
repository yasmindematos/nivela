# Visão do Produto: Nivela

> **Aviso:** Nivela é um produto **fictício**, criado como projeto de portfólio de Product Engineering. Empresas, usuários e números aqui são hipotéticos.

## Em uma frase

**Nivela é o "back-office" do professor autônomo de idiomas:** alunos, agenda, diário de aulas e cobrança em um só lugar, para que o professor passe menos tempo com planilhas e mais tempo fazendo cada aluno evoluir.

Mais do que um lugar para guardar dados, a Nivela acompanha o **dia a dia**: cada aula começa sabendo onde a anterior parou ([por quê](02-prd/prd-dia-a-dia.md)).

> *Slogan:* **Cada aluno, um nível acima.**

## Por que "Nivela"

O nome vem de **nível**. Professores de idiomas pensam a evolução do aluno em níveis (A1, A2, B1... até C2, no padrão europeu CEFR), e o produto usa esses mesmos níveis para organizar e mostrar o progresso. "Nivela" também sugere o verbo *nivelar*: elevar o patamar, tanto do aluno quanto da organização do professor.

A ideia de **evolução** guia o produto: além de organizar a rotina, a Nivela deve deixar visível o quanto cada aluno avançou, algo que o professor hoje não consegue mostrar com uma planilha.

## O problema

Professores autônomos de idiomas (aulas particulares, online ou presenciais) costumam gerenciar o negócio com uma colcha de retalhos:

| Tarefa | Ferramenta típica hoje | Dor |
|---|---|---|
| Lista de alunos | Planilha / WhatsApp | Informação espalhada, sem histórico |
| Agenda | Google Agenda | Remarcações manuais, faltas sem registro |
| Planos de aula | Google Docs / Word | Difícil reaproveitar e acompanhar progresso |
| Cobrança | Pix manual + anotações | Esquece quem pagou, constrangimento ao cobrar |

O resultado: **horas por semana em tarefas administrativas** que não geram receita, e perda de dinheiro com aulas não cobradas.

## Para quem

**Público principal (ICP):** professor autônomo de idiomas com 5 a 30 alunos ativos, que dá aulas online ou presenciais e cobra por pacote ou mensalidade.

Detalhes em [personas](01-discovery/personas.md).

## Proposta de valor

1. **Tudo do aluno em um lugar:** contato, nível, objetivos, histórico de aulas e pagamentos.
2. **Agenda que entende aulas:** registrar presença, falta e remarcação com um clique.
3. **Cada aula começa onde a outra parou:** fechar a aula leva 30 segundos (o que trabalhamos, dever e uma nota só sua), e esse registro volta na próxima aula e forma o diário do aluno.
4. **Mensagens prontas:** lembrete de aula e resumo para o aluno, abertos no WhatsApp para revisar e enviar.
5. **Cobrança sem constrangimento:** saber quem deve, quanto, e enviar lembrete pronto.
6. **Evolução visível** *(pós-MVP)*: linha do tempo do nível de cada aluno. Mostrar progresso ajuda o aluno a renovar o pacote, o que torna esta funcionalidade uma alavanca de retenção para o próprio professor.

## O que a Nivela **não** é (pelo menos no MVP)

- Não é uma plataforma de videochamada (o professor continua usando Meet/Zoom).
- Não é um marketplace para encontrar alunos.
- Não é um LMS para escolas grandes.

Dizer "não" deixa o MVP pequeno o bastante para ser construído em 8 semanas.

## Modelo de negócio (hipotético)

| Plano | Preço/mês | Limite |
|---|---|---|
| Free | R$ 0 | até 5 alunos |
| Pro | R$ 39 | alunos ilimitados, lembretes de cobrança, relatórios |

Hipótese a validar: o gatilho para pagar é **passar de 5 alunos**, quando a planilha começa a doer.

## Princípios de produto

- **Simples antes de completo:** cada tela resolve um trabalho.
- **Mobile-friendly:** professores consultam a agenda entre aulas, no celular.
- **Dados do professor são do professor:** exportação fácil, sem aprisionamento.
