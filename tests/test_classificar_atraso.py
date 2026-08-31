import pytest

from src.bibliotech import classificar_atraso

# Caixa preta — casos derivados de requisitos.md / RF03, sem olhar o código.
# RF03: 0 -> sem atraso; 1-7 -> leve; 8-30 -> moderado; >30 -> grave.


@pytest.mark.parametrize(
    "dias_atraso, esperado, caso",
    [
        (-5, "sem atraso", "CA01_entrada_invalida_negativa"),
        (0, "sem atraso", "CA02_limite_superior_sem_atraso"),
        (1, "atraso leve", "CA03_limite_inferior_leve"),
        (7, "atraso leve", "CA04_limite_superior_leve"),
        (8, "atraso moderado", "CA05_limite_inferior_moderado"),
        (30, "atraso moderado", "CA06_limite_superior_moderado"),
        (31, "atraso grave", "CA07_limite_inferior_grave"),
    ],
)
def test_classificar_atraso(dias_atraso, esperado, caso):
    resultado = classificar_atraso(dias_atraso)
    assert resultado == esperado, f"{caso}: dias_atraso={dias_atraso}"
