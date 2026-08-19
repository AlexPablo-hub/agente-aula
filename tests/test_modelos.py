import pytest

from notas.modelos import Aluno


def test_media_ponderada_calcula_corretamente():
    aluno = Aluno(matricula="1", nome="Ana", notas=[8, 6, 9])
    # (8*3 + 6*3 + 9*4) / 10 = (24 + 18 + 36) / 10 = 7.8
    assert aluno.media_ponderada() == pytest.approx(7.8)


def test_media_ponderada_exige_tres_notas():
    aluno = Aluno(matricula="1", nome="Ana", notas=[8, 6])
    with pytest.raises(ValueError):
        aluno.media_ponderada()


@pytest.mark.parametrize(
    "notas, esperado",
    [
        ([8, 8, 8], "aprovado"),
        ([6, 5, 5], "exame"),
        ([3, 4, 2], "reprovado"),
    ],
)
def test_situacao_classifica_corretamente(notas, esperado):
    aluno = Aluno(matricula="1", nome="Ana", notas=notas)
    assert aluno.situacao() == esperado
