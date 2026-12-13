# ADR-0007: Mensagens prontas por link do WhatsApp, sem integração

- **Status:** Aceita
- **Data:** 2026-12-13

## Contexto

As professoras falam com os alunos pelo WhatsApp. As [mensagens prontas](../../02-prd/prd-dia-a-dia.md#e7-mensagens-prontas) (lembrete de aula, resumo da aula e, depois, lembrete de pagamento) precisam chegar lá com o menor atrito possível, sem custo e sem expor dados dos alunos.

## Opções consideradas

1. **API oficial do WhatsApp Business (Cloud API):** envio automático e agendado. Mas cobra por conversa, exige conta empresarial verificada na Meta, modelos de mensagem aprovados e um número separado do pessoal. Também exige *webhooks* e guardar os telefones dos alunos num terceiro.
2. **E-mail automático:** simples de automatizar, mas os alunos quase não leem e-mail de professor particular.
3. **Link `wa.me` com o texto preenchido:** a Nivela monta o texto e um link como `https://wa.me/5511987654321?text=Oi%2C%20Ana!...`. O link abre o WhatsApp da professora (no celular ou no WhatsApp Web) com a mensagem pronta para revisar e enviar.

## Decisão

**Opção 3: link `wa.me`, gerado pela API em `GET /lessons/{id}/message?kind=reminder|summary`.**

- A resposta traz `text` (para copiar) e `whatsapp_url` (é `null` se o aluno não tem telefone válido).
- Telefones brasileiros são normalizados: só os dígitos, com o código do país `55` na frente quando falta.
- O texto é codificado para URL (espaços viram `%20`, quebras de linha viram `%0A`).
- A função que monta o resumo recebe **só** o conteúdo e o dever. Ela nem recebe a nota privada, e um teste garante que a nota nunca aparece.

## Consequências

- ➕ Custo zero, nenhuma aprovação e nenhuma dependência externa no backend.
- ➕ A mensagem sai do número da própria professora, mantendo a relação pessoal com o aluno.
- ➕ A professora sempre revisa antes de enviar, o que evita mensagem errada automática.
- ➖ Nada é automático: cada mensagem precisa de um toque. Lembretes agendados exigiriam a opção 1, e ficam no backlog.
- ➖ A Nivela não sabe se a mensagem foi enviada de fato, só que o link foi gerado (evento `message_generated`).
