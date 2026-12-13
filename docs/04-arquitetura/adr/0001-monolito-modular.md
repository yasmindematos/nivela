# ADR-0001: Monólito modular em vez de microsserviços

- **Status:** Aceita
- **Data:** 2026-12-13

## Contexto

A Nivela é desenvolvida por uma pessoa, em 8 semanas, com poucos usuários previstos no início. Precisamos de uma arquitetura que permita entregar rápido e aprender.

## Opções consideradas

1. **Microsserviços** (um serviço para alunos, outro para pagamentos...)
   - Prós: escala por partes; times independentes
   - Contras: muita infraestrutura (rede, deploy de vários serviços, consistência de dados); não temos vários times
2. **Monólito modular** (uma API só, organizada em módulos por domínio)
   - Prós: simples de rodar, testar e implantar; um único deploy
   - Contras: se crescer muito, pode precisar ser dividido

## Decisão

**Monólito modular.** Uma API FastAPI com routers separados por domínio (`students`, `lessons`, `payments`). A separação em módulos mantém aberta a opção de extrair serviços no futuro, se houver motivo real.

## Consequências

- ➕ Um comando sobe o backend inteiro; deploy único.
- ➕ Testes simples, sem simular comunicação entre serviços.
- ➖ Precisamos de disciplina para que um módulo não acesse diretamente as tabelas do outro.
