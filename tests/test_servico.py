from pathlib import Path

import pytest

from notas.servico import ServicoNotas


@pytest.fixture
def servico(tmp_path: Path) -> ServicoNotas:
    return ServicoNotas(tmp_path / "alunos.csv")


def test_cadastrar_e_listar_aluno(servico: ServicoNotas):
    servico.cadastrar_aluno("001", "Bia")
    turma = servico.listar_turma()
    assert len(turma) == 1
    assert turma[0].nome == "Bia"


def test_nao_permite_matricula_duplicada(servico: ServicoNotas):
    servico.cadastrar_aluno("001", "Bia")
    with pytest.raises(ValueError):
        servico.cadastrar_aluno("001", "Bia")


def test_lancar_notas_e_calcular_media(servico: ServicoNotas):
    servico.cadastrar_aluno("001", "Bia")
    aluno = servico.lancar_notas("001", [7, 7, 7])
    assert aluno.media_ponderada() == pytest.approx(7.0)
    assert aluno.situacao() == "aprovado"


def test_lancar_notas_falha_para_matricula_inexistente(servico: ServicoNotas):
    with pytest.raises(ValueError):
        servico.lancar_notas("999", [7, 7, 7])


def test_remover_aluno(servico: ServicoNotas):
    servico.cadastrar_aluno("001", "Bia")
    servico.remover_aluno("001")
    assert servico.listar_turma() == []


def test_persistencia_em_csv(tmp_path: Path):
    caminho = tmp_path / "alunos.csv"
    servico1 = ServicoNotas(caminho)
    servico1.cadastrar_aluno("001", "Bia")
    servico1.lancar_notas("001", [8, 8, 8])

    servico2 = ServicoNotas(caminho)
    turma = servico2.listar_turma()
    assert len(turma) == 1
    assert turma[0].media_ponderada() == pytest.approx(8.0)
