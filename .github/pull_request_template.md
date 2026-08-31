# Missão QA — BiblioTech

## Equipe

**Equipe:** Rafael Martins Alves, Octávio Augusto, Arthur Marzano

**Integrantes:**
- Rafael Martins Alves — RA 325210271
- Octávio Augusto — RA 326138211
- Arthur Marzano — RA 32524206

---

# Requisitos verificados

- [x] RF01
- [x] RF02
- [x] RF03

---

# Caixa Preta

## Quantidade de casos

Resposta: 20 casos parametrizados (6 para RF01, 7 para RF02, 7 para RF03), todos derivados
apenas de `requisitos.md`, antes de abrir `src/bibliotech.py`.

## Técnicas utilizadas

- [x] Particionamento de equivalência
- [x] Valores-limite
- [x] Cenários positivos
- [x] Cenários negativos

## Principal descoberta

Resposta: o caso de fronteira de RF01 (`emprestimos_ativos=3`) já revela, só com caixa
preta, que o sistema permite um empréstimo que o requisito diz que deveria recusar.

---

# Caixa Branca

## Decisões analisadas

Resposta: as 3 decisões de `pode_emprestar` (`not usuario_ativo`, `possui_pendencia`,
`emprestimos_ativos > LIMITE_EMPRESTIMOS`), as 2 de `calcular_multa`
(`dias_atraso <= 0`, `dias_atraso <= 7`) e as 4 de `classificar_atraso`
(`<=0`, `<=7`, `<=30`, `else`) — ramo verdadeiro e falso de cada uma.

## Novos testes criados após analisar o código

Resposta: os casos já cobriam 100% dos branches; a leitura do código confirmou a causa raiz
do BUG-01 (`>` em vez de `>=` na comparação com `LIMITE_EMPRESTIMOS`) e permitiu documentá-la
com precisão no roteiro de testes (CT-02), sem precisar de casos extras.

---

# Cobertura

## Cobertura de linhas

100 %

## Cobertura de branches

100 %

---

# Execução

**Total de testes:** 21

**Testes aprovados:** 20

**Testes reprovados:** 1 (`CP05_fronteira_RF01_tres_emprestimos`)

---

# Defeitos encontrados

## BUG-01

**Requisito associado:** RF01

**Caso de teste:** CT-02

**Entrada utilizada:** `pode_emprestar(True, False, 3)`

**Resultado esperado:** `False`

**Resultado obtido:** `True`

**Prioridade:** Alta

**Justificativa:** o código usa `emprestimos_ativos > LIMITE_EMPRESTIMOS` (bloqueia só a
partir de 4), mas o RF01 exige "menos de 3 empréstimos ativos" para liberar, ou seja, deve
bloquear a partir de exatamente 3. Detalhes em `docs/roteiro_testes.md`.

---

# GitHub Actions

Resultado da pipeline:

- [ ] Sucesso
- [x] Falha

## Interpretação

Explique por que a pipeline apresentou esse resultado.

Resposta: a pipeline falha porque o teste `CP05_fronteira_RF01_tres_emprestimos` está
correto e o código não implementa o RF01 corretamente na fronteira. Um pipeline vermelho
aqui é sucesso da atividade de QA, não um teste quebrado — ele não deve ser "consertado"
alterando a asserção, e sim usado como evidência para barrar o deploy até o defeito ser
corrigido.

---

# Parecer de QA

A equipe recomenda:

- [ ] APROVAR PARA PRODUÇÃO
- [x] NÃO APROVAR PARA PRODUÇÃO

## Justificativa

Utilize evidências obtidas durante os testes.

Resposta: RF02 e RF03 passaram em todos os casos de partição e fronteira testados (100% de
cobertura de linhas e branches). RF01, porém, falha exatamente no valor de fronteira do
limite de empréstimos: um usuário com 3 empréstimos ativos consegue emprestar um 4º livro,
contrariando a regra "menos de 3 empréstimos ativos" (BUG-01, prioridade Alta). Recomendamos
não aprovar a versão para produção até a condição em `pode_emprestar` ser corrigida de `>`
para `>=` e a suíte voltar a ficar 100% verde.

---

# Reflexão

## Um teste criado exclusivamente a partir dos requisitos

Resposta: CT-02 (`pode_emprestar(True, False, 3)` → `False`) foi escrito só olhando
`requisitos.md`, sem conhecer a implementação, e já foi suficiente para encontrar o BUG-01.

## Um teste cuja importância ficou mais clara depois da análise do código

Resposta: os testes de fronteira de `calcular_multa` e `classificar_atraso` (7/8 e 30/31) —
só ao ver os `if`/`elif` em cascata ficou explícito que cada fronteira é o ponto exato onde o
código muda de ramo, e por isso é onde um off-by-one se esconderia.

## Cobertura elevada significa necessariamente ausência de defeitos?

Resposta: não. A suíte atinge 100% de linhas e branches e mesmo assim contém um defeito
confirmado (BUG-01) — cobertura mede quanto código foi executado, não se o resultado
produzido está correto.
