# Relatório final — Missão QA: BiblioTech

**Equipe:** Rafael Martins Alves (RA 325210271), Octávio Augusto (RA 326138211), Arthur Marzano (RA 32524206)
**Data:** 2026-08-31
**Repositório base:** [SilV1966/bibliotech-testing-lab](https://github.com/SilV1966/bibliotech-testing-lab) (pasta `template_aluno/`)

Este documento reúne, num só lugar, tudo que foi produzido na atividade e as evidências
pedidas no enunciado. Os artefatos completos (por caso de teste) estão em `docs/`.

---

## 1. O que foi verificado

| Requisito | Descrição | Resultado |
|---|---|---|
| RF01 | Permissão para empréstimo | **Falhou** — defeito encontrado (BUG-01) |
| RF02 | Cálculo de multa por atraso | Passou em todos os casos |
| RF03 | Classificação de atraso | Passou em todos os casos |

**Pergunta da missão — a versão pode ir para produção?**
**Não.** RF02 e RF03 estão corretos, mas RF01 falha exatamente no valor de fronteira do
limite de empréstimos. Ver parecer completo na seção 6.

---

## 2. Etapa 1 — Caixa preta

Casos elaborados **apenas a partir do enunciado da atividade** (RF01/RF02/RF03), antes de
abrir `src/bibliotech.py`, cobrindo cenário válido → inválido → fronteira inferior →
fronteira superior, com partições de equivalência e valores-limite:

- `tests/test_pode_emprestar.py` — 6 casos (CP01–CP06)
- `tests/test_calcular_multa.py` — 7 casos (CM01–CM07)
- `tests/test_classificar_atraso.py` — 7 casos (CA01–CA07)

Documentação detalhada caso a caso: [`docs/roteiro_testes.md`](docs/roteiro_testes.md).

O caso `CP05` (usuário com exatamente 3 empréstimos ativos deveria ser recusado) já revelou
o defeito só com base no enunciado, sem nunca ter olhado o código.

---

## 3. Etapa 2 — Caixa branca

Depois de abrir `src/bibliotech.py`, mapeamos as 9 decisões do código e conferimos que os
casos de caixa preta já exercitavam os dois ramos (verdadeiro/falso) de cada uma:

- `pode_emprestar`: `not usuario_ativo`, `possui_pendencia`, `emprestimos_ativos > LIMITE_EMPRESTIMOS`
- `calcular_multa`: `dias_atraso <= 0`, `dias_atraso <= 7`
- `classificar_atraso`: `<= 0`, `<= 7`, `<= 30`, `else`

Não foi necessário nenhum caso novo — a leitura do código serviu para **confirmar a causa
raiz** do BUG-01 (ver seção 5), não para achar branches sem cobertura.

---

## 4. Cobertura

Comando executado:

```bash
pytest --cov=src --cov-branch --cov-report=term-missing
```

Resultado:

```
Name                Stmts   Miss Branch BrPart  Cover   Missing
---------------------------------------------------------------
src/__init__.py         0      0      0      0   100%
src/bibliotech.py      24      0     16      0   100%
---------------------------------------------------------------
TOTAL                  24      0     16      0   100%

1 failed, 20 passed in 0.05s
```

**100% de cobertura de linhas e 100% de branches**, acima da meta de 90% — sem nenhum teste
criado só para inflar o número (todos os 20 casos mapeiam para uma partição ou fronteira de
RF01/RF02/RF03).

> Cobertura de 100% não significa ausência de defeitos: essa mesma suíte, com 100% de
> linhas/branches, tem um teste vermelho por causa de um defeito real (BUG-01).

---

## 5. Defeito encontrado — BUG-01

| Campo | Valor |
|---|---|
| Requisito | RF01 |
| Caso de teste | CP05 / CT-02 |
| Entrada | `pode_emprestar(True, False, 3)` |
| Esperado | `False` |
| Obtido | `True` |
| Prioridade | Alta |

**Causa raiz:** em `src/bibliotech.py`, a condição é
`if emprestimos_ativos > LIMITE_EMPRESTIMOS: return False`, ou seja, só bloqueia a partir de
**4** empréstimos. O RF01 exige "menos de 3 empréstimos ativos" para liberar, o que significa
bloquear já a partir de **3**. A correção (não aplicada por nós — QA não corrige `src/`, ver
Regra 2 do enunciado) seria trocar `>` por `>=`.

Evidência (saída real do pytest):

```
tests/test_pode_emprestar.py::test_pode_emprestar[True-False-3-False-CP05_fronteira_RF01_tres_emprestimos] FAILED

E   AssertionError: CP05_fronteira_RF01_tres_emprestimos: pode_emprestar(True, False, 3)
    retornou True, esperado False pelo RF01
    (usuario com 3 emprestimos ativos NAO deve poder emprestar)
```

Registro completo em [`docs/roteiro_testes.md`](docs/roteiro_testes.md#bug-01).

---

## 6. Parecer final de QA

- [ ] Aprovar para produção
- [x] **Não aprovar para produção**

**Justificativa:** RF02 e RF03 passaram em 100% dos casos de partição e fronteira testados.
RF01 falha num caso de fronteira de alta prioridade (usuário no limite exato de empréstimos
ativos consegue pegar um livro a mais do que deveria). Recomendamos corrigir a condição em
`pode_emprestar` e reexecutar a suíte antes de liberar a versão.

Parecer completo com reflexões da equipe: [`.github/pull_request_template.md`](.github/pull_request_template.md).

---

## 7. Entregáveis desta missão

- [x] Casos de teste (caixa preta e caixa branca) — `docs/roteiro_testes.md`
- [x] Testes automatizados — `tests/test_pode_emprestar.py`, `tests/test_calcular_multa.py`, `tests/test_classificar_atraso.py`
- [x] Matriz de rastreabilidade — `docs/matriz_rastreabilidade.md`
- [x] Evidência de cobertura (100% linhas / 100% branches) — seção 4 acima
- [x] Registro de defeito — BUG-01 em `docs/roteiro_testes.md`
- [x] Mini Plano de Testes — `docs/plano_testes.md`
- [x] Pull Request com GitHub Actions executando a suíte
- [x] Parecer de QA — seção 6 acima

---

## 8. Observações sobre o template recebido

Duas coisas fora do escopo dos requisitos que valem registrar (não foram corrigidas, por não
serem parte de `tests/` ou `docs/`):

1. A pasta de produção veio nomeada `scr/` em vez de `src/`, o que quebrava
   `tests/test_smoke.py` de imediato. Renomeada para `src/` só para o ambiente funcionar.
2. `requirements-dev.txt` pina `pytest==9.1.1`, versão que não existe no PyPI no momento
   desta execução (usamos `pytest==8.4.2`, mesma major, para rodar a suíte localmente).
