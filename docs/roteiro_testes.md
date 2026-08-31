  # Roteiro de Testes — BiblioTech

Utilize o modelo abaixo para documentar os casos de teste.

Copie a estrutura para cada novo caso.

A suíte completa (20 casos parametrizados) está em `tests/test_pode_emprestar.py`,
`tests/test_calcular_multa.py` e `tests/test_classificar_atraso.py`. Os casos abaixo
documentam os representantes de cada partição/fronteira por requisito.

---

# CT-01

## Requisito

RF01

## Título

Usuário ativo, sem pendência e com 0 empréstimos pode emprestar.

## Tipo

- [x] Caixa Preta
- [ ] Caixa Branca

## Prioridade

- [x] Alta
- [ ] Média
- [ ] Baixa

## Objetivo

Confirmar o cenário válido básico do RF01.

## Pré-condições

Nenhuma.

## Dados de teste

`usuario_ativo=True, possui_pendencia=False, emprestimos_ativos=0`

## Passos

1. Executar `pode_emprestar(True, False, 0)`.
2. Comparar o retorno com o resultado esperado.

## Resultado esperado

`True`

## Resultado obtido

`True`

## Status

- [x] PASSOU
- [ ] FALHOU

## Técnica utilizada

- [ ] Particionamento de equivalência
- [ ] Análise de valor-limite
- [x] Cenário positivo
- [ ] Cenário negativo
- [ ] Caminho estrutural
- [ ] Outro

## Evidência

`tests/test_pode_emprestar.py::test_pode_emprestar[True-False-0-True-CP01_cenario_valido] PASSED`

## Observações

-

---

# CT-02

## Requisito

RF01

## Título

Usuário com exatamente 3 empréstimos ativos NÃO pode emprestar (fronteira).

## Tipo

- [ ] Caixa Preta
- [x] Caixa Branca

## Prioridade

- [x] Alta
- [ ] Média
- [ ] Baixa

## Objetivo

Verificar o valor de fronteira do RF01 ("menos de 3 empréstimos ativos"), que corresponde
à decisão `emprestimos_ativos > LIMITE_EMPRESTIMOS` no código.

## Pré-condições

Usuário ativo e sem pendência.

## Dados de teste

`usuario_ativo=True, possui_pendencia=False, emprestimos_ativos=3`

## Passos

1. Executar `pode_emprestar(True, False, 3)`.
2. Comparar o retorno com o resultado esperado.

## Resultado esperado

`False`

## Resultado obtido

`True`

## Status

- [ ] PASSOU
- [x] FALHOU

## Técnica utilizada

- [ ] Particionamento de equivalência
- [x] Análise de valor-limite
- [ ] Cenário positivo
- [ ] Cenário negativo
- [x] Caminho estrutural
- [ ] Outro

## Evidência

`tests/test_pode_emprestar.py::test_pode_emprestar[True-False-3-False-CP05_fronteira_RF01_tres_emprestimos] FAILED`
— ver BUG-01.

## Observações

Ver registro de defeito BUG-01 abaixo.

---

# CT-03

## Requisito

RF02

## Título

Multa para 10 dias de atraso confere com o exemplo do requisito.

## Tipo

- [x] Caixa Preta
- [ ] Caixa Branca

## Prioridade

- [ ] Alta
- [x] Média
- [ ] Baixa

## Objetivo

Confirmar a fórmula "R$14 + R$3/dia excedente" para atraso acima de 7 dias.

## Pré-condições

Nenhuma.

## Dados de teste

`dias_atraso=10`

## Passos

1. Executar `calcular_multa(10)`.
2. Comparar o retorno com o resultado esperado.

## Resultado esperado

`23.0`

## Resultado obtido

`23.0`

## Status

- [x] PASSOU
- [ ] FALHOU

## Técnica utilizada

- [ ] Particionamento de equivalência
- [ ] Análise de valor-limite
- [x] Cenário positivo
- [ ] Cenário negativo
- [ ] Caminho estrutural
- [ ] Outro

## Evidência

`tests/test_calcular_multa.py::test_calcular_multa[10-23.0-CM07_exemplo_dos_requisitos] PASSED`

## Observações

-

---

# CT-04

## Requisito

RF02

## Título

Fronteira 7/8 dias de atraso (troca de faixa de multa).

## Tipo

- [ ] Caixa Preta
- [x] Caixa Branca

## Prioridade

- [x] Alta
- [ ] Média
- [ ] Baixa

## Objetivo

Garantir que os dois ramos da decisão `dias_atraso <= 7` sejam exercitados.

## Pré-condições

Nenhuma.

## Dados de teste

`dias_atraso=7` e `dias_atraso=8`

## Passos

1. Executar `calcular_multa(7)` e `calcular_multa(8)`.
2. Comparar os retornos com os resultados esperados.

## Resultado esperado

`14.0` e `17.0`

## Resultado obtido

`14.0` e `17.0`

## Status

- [x] PASSOU
- [ ] FALHOU

## Técnica utilizada

- [ ] Particionamento de equivalência
- [x] Análise de valor-limite
- [ ] Cenário positivo
- [ ] Cenário negativo
- [x] Caminho estrutural
- [ ] Outro

## Evidência

`tests/test_calcular_multa.py::test_calcular_multa[7-14.0-CM05_limite_superior_faixa_leve] PASSED`
`tests/test_calcular_multa.py::test_calcular_multa[8-17.0-CM06_limite_inferior_faixa_alta] PASSED`

## Observações

-

---

# CT-05

## Requisito

RF03

## Título

Fronteira 30/31 dias de atraso (moderado → grave).

## Tipo

- [ ] Caixa Preta
- [x] Caixa Branca

## Prioridade

- [x] Alta
- [ ] Média
- [ ] Baixa

## Objetivo

Garantir que os dois ramos da última decisão de `classificar_atraso` (`<= 30` / `else`)
sejam exercitados.

## Pré-condições

Nenhuma.

## Dados de teste

`dias_atraso=30` e `dias_atraso=31`

## Passos

1. Executar `classificar_atraso(30)` e `classificar_atraso(31)`.
2. Comparar os retornos com os resultados esperados.

## Resultado esperado

`"atraso moderado"` e `"atraso grave"`

## Resultado obtido

`"atraso moderado"` e `"atraso grave"`

## Status

- [x] PASSOU
- [ ] FALHOU

## Técnica utilizada

- [ ] Particionamento de equivalência
- [x] Análise de valor-limite
- [ ] Cenário positivo
- [ ] Cenário negativo
- [x] Caminho estrutural
- [ ] Outro

## Evidência

`tests/test_classificar_atraso.py::test_classificar_atraso[30-atraso moderado-CA06_limite_superior_moderado] PASSED`
`tests/test_classificar_atraso.py::test_classificar_atraso[31-atraso grave-CA07_limite_inferior_grave] PASSED`

## Observações

-

---

# Registro de Defeito

Utilize esta estrutura quando houver divergência.

## BUG-01

### Requisito associado

RF01 — Permissão para empréstimo.

### Caso de teste

CT-02

### Entrada utilizada

`pode_emprestar(usuario_ativo=True, possui_pendencia=False, emprestimos_ativos=3)`

### Resultado esperado

`False` — o requisito exige "menos de 3 empréstimos ativos" para permitir novo empréstimo,
logo com 3 empréstimos ativos o empréstimo deve ser recusado.

### Resultado obtido

`True`

### Prioridade sugerida

- [x] Alta
- [ ] Média
- [ ] Baixa

### Evidência

```
FAILED tests/test_pode_emprestar.py::test_pode_emprestar[True-False-3-False-CP05_fronteira_RF01_tres_emprestimos]
AssertionError: pode_emprestar(True, False, 3) retornou True, esperado False
```

### Justificativa

Em `src/bibliotech.py`, a condição está implementada como
`if emprestimos_ativos > LIMITE_EMPRESTIMOS: return False`, ou seja, só bloqueia quando o
usuário já tem **mais** de 3 empréstimos (4+). O requisito pede "menos de 3" para liberar,
o que bloqueia a partir de exatamente 3. A condição correta seria
`if emprestimos_ativos >= LIMITE_EMPRESTIMOS`.

### Observações

Defeito só é encontrado analisando o valor de fronteira (3); qualquer teste apenas com
valores "confortáveis" (0, 1, 2 ou 5+) não o revela.
