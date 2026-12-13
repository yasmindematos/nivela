"""O "agora" da API.

As rotas pedem a hora atual por esta função (com Depends), em vez de chamar
datetime.now() direto. Assim os testes trocam o relógio por uma data fixa e
não dependem do dia em que rodam. Esse padrão se chama injeção de dependência.

Horário local, sem fuso: ver docs/04-arquitetura/adr/0006-diario-na-tabela-de-aulas.md
"""

from datetime import datetime


def get_now() -> datetime:
    return datetime.now()
