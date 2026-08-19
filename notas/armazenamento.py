"""Persistência dos alunos em um arquivo CSV local."""
import csv
from pathlib import Path

from .modelos import Aluno

CAMPOS = ["matricula", "nome", "nota1", "nota2", "nota3"]


def carregar(caminho: Path) -> dict[str, Aluno]:
    """Lê o CSV e devolve um dicionário matrícula -> Aluno."""
    alunos: dict[str, Aluno] = {}
    if not caminho.exists():
        return alunos
    with caminho.open("r", encoding="utf-8", newline="") as arquivo:
        leitor = csv.DictReader(arquivo)
        for linha in leitor:
            notas = [
                float(linha[campo])
                for campo in ("nota1", "nota2", "nota3")
                if linha.get(campo)
            ]
            alunos[linha["matricula"]] = Aluno(
                matricula=linha["matricula"], nome=linha["nome"], notas=notas
            )
    return alunos


def salvar(caminho: Path, alunos: dict[str, Aluno]) -> None:
    """Grava o dicionário de alunos no CSV, sobrescrevendo o arquivo."""
    with caminho.open("w", encoding="utf-8", newline="") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=CAMPOS)
        escritor.writeheader()
        for aluno in alunos.values():
            notas = list(aluno.notas) + [None] * (3 - len(aluno.notas))
            escritor.writerow(
                {
                    "matricula": aluno.matricula,
                    "nome": aluno.nome,
                    "nota1": notas[0] if notas[0] is not None else "",
                    "nota2": notas[1] if notas[1] is not None else "",
                    "nota3": notas[2] if notas[2] is not None else "",
                }
            )
