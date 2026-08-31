# Mini Plano de Testes — BiblioTech

## 1. Identificação

**Equipe:** Rafael Martins Alves, Octávio Augusto, Arthur Marzano

**Integrantes:**
- Rafael Martins Alves — RA 325210271
- Octávio Augusto — RA 326138211
- Arthur Marzano — RA 32524206

**Data:** 2026-08-31

---

## 2. Objetivo

Descreva o objetivo da atividade de teste.

Resposta: verificar se o módulo de empréstimos (RF01, RF02, RF03) implementa corretamente as
regras descritas em `requisitos.md`, usando caixa preta e caixa branca, e produzir evidências
suficientes para recomendar ou não a liberação da versão para produção.

---

## 3. Escopo

### Funcionalidades que serão testadas

- RF01 — Permissão para empréstimo (`pode_emprestar`)
- RF02 — Cálculo de multa por atraso (`calcular_multa`)
- RF03 — Classificação de atraso (`classificar_atraso`)

### Fora do escopo

- interface gráfica, banco de dados, autenticação, segurança, desempenho, acessibilidade,
  integração externa, validação de tipos e persistência (conforme `requisitos.md`).

---

## 4. Estratégia

### Caixa Preta

Marque as técnicas utilizadas:

- [x] Particionamento de equivalência
- [x] Análise de valores-limite
- [x] Cenários positivos
- [x] Cenários negativos

### Caixa Branca

Preencher após o checkpoint.

Aspectos estruturais analisados:

- as 3 decisões de `pode_emprestar` (`not usuario_ativo`, `possui_pendencia`,
  `emprestimos_ativos > LIMITE_EMPRESTIMOS`), ramo verdadeiro e falso de cada uma;
- as 2 decisões de `calcular_multa` (`dias_atraso <= 0`, `dias_atraso <= 7`);
- as 4 ramos de `classificar_atraso` (`<=0`, `<=7`, `<=30`, `else`).

---

## 5. Ambiente

**Sistema operacional:** macOS (Darwin)

**Versão do Python:** 3.9.6

**Framework de testes:** pytest 8.4.2 + pytest-cov 7.1.0

**Repositório:** SilV1966/bibliotech-testing-lab (pasta `template_aluno/`)

---

## 6. Critérios de entrada

Quais condições devem estar atendidas antes da execução dos testes?

- código de produção (`src/bibliotech.py`) e `requisitos.md` disponíveis;
- ambiente Python com pytest/pytest-cov instalado.

---

## 7. Critérios de saída

Quando a equipe considerará a atividade de teste concluída?

- RF01, RF02 e RF03 com pelo menos 4 casos de teste cada;
- suíte executada e evidência de cobertura ≥ 90% coletada;
- defeitos encontrados registrados no roteiro de testes;
- parecer de QA emitido com base nas evidências.

---

## 8. Riscos

| Risco | Impacto | Mitigação |
|---|---|---|
| Tempo limitado da atividade | Cobertura incompleta | Priorizar casos de fronteira sobre casos redundantes |
| Pin de dependência inexistente (`pytest==9.1.1` em `requirements-dev.txt`) | Ambiente não instala | Instalar versão compatível disponível (8.4.2) localmente |

---

## 9. Entregáveis

- [x] Casos de teste
- [x] Testes automatizados
- [x] Matriz de rastreabilidade
- [x] Evidência de cobertura
- [x] Registro de defeitos
- [x] Pull Request
- [x] Parecer de QA

---

## 10. Observações

- `requisitos.md` neste repositório está incompleto (só traz a premissa de `usuario_ativo`,
  sem as tabelas de RF01/RF02/RF03). Os casos abaixo usam as regras completas do enunciado da
  aula (RF01/RF02/RF03), que batem com o comportamento esperado do código.
- A pasta de produção estava nomeada `scr/` em vez de `src/`, quebrando `tests/test_smoke.py`
  logo na etapa de preparação. Corrigida para `src/` (typo de empacotamento do template).
