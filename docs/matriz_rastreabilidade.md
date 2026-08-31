# Matriz de Rastreabilidade — BiblioTech

## Objetivo

Relacionar requisitos aos casos de teste e verificar se todos os requisitos possuem evidências de validação.

---

| Requisito | Casos de Caixa Preta | Casos de Caixa Branca | Coberto? |
|---|---|---|---|
| RF01 | CT-01 (test_pode_emprestar: CP01–CP04, CP06) | CT-02 (CP05 — fronteira, BUG-01) | Sim |
| RF02 | CT-03 (test_calcular_multa: CM01–CM07) | CT-04 (fronteira 7/8) | Sim |
| RF03 | (test_classificar_atraso: CA01–CA04, CA07) | CT-05 (fronteira 30/31) | Sim |

---

# Análise

## Existe requisito sem teste?

Resposta: Não. RF01, RF02 e RF03 possuem casos de caixa preta e de caixa branca.

---

## Existe caso de teste sem requisito claramente associado?

Resposta: Não. `tests/test_smoke.py` (import do módulo) não valida uma regra de negócio, mas
também não é um caso de teste funcional — é apenas o smoke test de ambiente.

---

## Qual requisito apresentou maior risco durante a atividade?

Resposta: RF01. É o único dos três em que a caixa preta (baseada só em `requisitos.md`) já
seria suficiente para achar o defeito, desde que o valor de fronteira (3) fosse testado; a
caixa branca confirmou a causa exata no código (BUG-01).

---

## Justificativa

RF02 e RF03 bateram com o comportamento esperado em todas as fronteiras testadas (0, 1, 7, 8,
30, 31) — nenhum defeito encontrado. RF01 falhou exatamente na fronteira do limite de
empréstimos (3), evidenciando que o código usa `>` onde o requisito pede `>=` (menos de 3
para liberar = bloquear a partir de 3).

---

# Cobertura

## Cobertura de linhas

Resultado:

100 %

## Cobertura de branches

Resultado:

100 %

(saída de `pytest --cov=src --cov-branch --cov-report=term-missing`: 24/24 linhas, 16/16
branches — ver `tests/`)

---

# Observações

- Cobertura de 100% não significa ausência de defeitos: BUG-01 foi encontrado com a suíte que
  já atinge 100% de linhas/branches, porque a cobertura mede execução, não corretude do
  resultado.
