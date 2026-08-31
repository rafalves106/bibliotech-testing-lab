import pytest

from src.bibliotech import pode_emprestar

# Caixa preta — casos derivados de requisitos.md / RF01, sem olhar o código.
# RF01: usuario ativo, sem pendencia e com MENOS de 3 emprestimos ativos.


@pytest.mark.parametrize(
    "usuario_ativo, possui_pendencia, emprestimos_ativos, esperado, caso",
    [
        (True, False, 0, True, "CP01_cenario_valido"),
        (False, False, 0, False, "CP02_usuario_inativo"),
        (True, True, 0, False, "CP03_usuario_com_pendencia"),
        (True, False, 2, True, "CP04_limite_inferior_valido"),
        (True, False, 3, False, "CP05_fronteira_RF01_tres_emprestimos"),
        (True, False, 4, False, "CP06_acima_do_limite"),
    ],
)
def test_pode_emprestar(usuario_ativo, possui_pendencia, emprestimos_ativos, esperado, caso):
    resultado = pode_emprestar(usuario_ativo, possui_pendencia, emprestimos_ativos)
    assert resultado is esperado, (
        f"{caso}: pode_emprestar({usuario_ativo}, {possui_pendencia}, {emprestimos_ativos}) "
        f"retornou {resultado}, esperado {esperado} pelo RF01 "
        f"(usuario com 3 emprestimos ativos NAO deve poder emprestar)"
    )
