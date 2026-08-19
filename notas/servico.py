"""Regras de negócio do sistema de notas."""
from pathlib import Path

from .armazenamento import carregar, salvar
from .modelos import Aluno


class ServicoNotas:
    """Orquestra cadastro, lançamento de notas e listagem da turma."""

    def __init__(self, caminho_csv: Path):
        self.caminho_csv = caminho_csv
        self.alunos = carregar(caminho_csv)

    def cadastrar_aluno(self, matricula: str, nome: str) -> Aluno:
        """Cadastra um aluno novo. Falha se a matrícula já existir."""
        if matricula in self.alunos:
            raise ValueError(f"matrícula {matricula} já cadastrada")
        aluno = Aluno(matricula=matricula, nome=nome)
        self.alunos[matricula] = aluno
        self._persistir()
        return aluno

    def remover_aluno(self, matricula: str) -> None:
        """Remove um aluno cadastrado."""
        if matricula not in self.alunos:
            raise ValueError(f"matrícula {matricula} não encontrada")
        del self.alunos[matricula]
        self._persistir()

    def lancar_notas(self, matricula: str, notas: list[float]) -> Aluno:
        """Lança as 3 avaliações de um aluno já cadastrado."""
        if matricula not in self.alunos:
            raise ValueError(f"matrícula {matricula} não encontrada")
        if len(notas) != 3:
            raise ValueError("informe exatamente 3 notas")
        aluno = self.alunos[matricula]
        aluno.notas = list(notas)
        self._persistir()
        return aluno

    def listar_turma(self) -> list[Aluno]:
        """Devolve os alunos cadastrados, ordenados por nome."""
        return sorted(self.alunos.values(), key=lambda aluno: aluno.nome)

    def _persistir(self) -> None:
        salvar(self.caminho_csv, self.alunos)
