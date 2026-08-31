import pytest

from src.bibliotech import calcular_multa

# Caixa preta — casos derivados de requisitos.md / RF02, sem olhar o código.
# RF02: 0 ou menos -> R$0; 1-7 dias -> R$2/dia; acima de 7 -> R$14 + R$3/dia excedente.


@pytest.mark.parametrize(
    "dias_atraso, esperado, caso",
    [
        (0, 0.0, "CM01_sem_atraso"),
        (-5, 0.0, "CM02_entrada_invalida_negativa"),
        (1, 2.0, "CM03_limite_inferior_faixa_leve"),
        (3, 6.0, "CM04_exemplo_dos_requisitos"),
        (7, 14.0, "CM05_limite_superior_faixa_leve"),
        (8, 17.0, "CM06_limite_inferior_faixa_alta"),
        (10, 23.0, "CM07_exemplo_dos_requisitos"),
    ],
)
def test_calcular_multa(dias_atraso, esperado, caso):
    resultado = calcular_multa(dias_atraso)
    assert resultado == pytest.approx(esperado), f"{caso}: dias_atraso={dias_atraso}"
