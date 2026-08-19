"""Interface de linha de comando do sistema de notas."""
from pathlib import Path

from .servico import ServicoNotas

CAMINHO_PADRAO = Path("alunos.csv")

MENU = """
=== Sistema de Notas ===
1. Cadastrar aluno
2. Lançar notas
3. Remover aluno
4. Listar turma
5. Sair
"""


def executar(servico: ServicoNotas | None = None) -> None:
    """Loop principal do menu interativo."""
    servico = servico or ServicoNotas(CAMINHO_PADRAO)
    while True:
        print(MENU)
        opcao = input("Escolha uma opção: ").strip()
        if opcao == "1":
            _cadastrar(servico)
        elif opcao == "2":
            _lancar_notas(servico)
        elif opcao == "3":
            _remover(servico)
        elif opcao == "4":
            _imprimir_tabela(servico.listar_turma())
        elif opcao == "5":
            print("Até mais.")
            break
        else:
            print("Opção inválida.")


def _cadastrar(servico: ServicoNotas) -> None:
    matricula = input("Matrícula: ").strip()
    nome = input("Nome: ").strip()
    try:
        servico.cadastrar_aluno(matricula, nome)
        print(f"Aluno {nome} cadastrado.")
    except ValueError as erro:
        print(f"Erro: {erro}")


def _lancar_notas(servico: ServicoNotas) -> None:
    matricula = input("Matrícula: ").strip()
    try:
        notas = [float(input(f"Nota {i + 1}: ").strip()) for i in range(3)]
        aluno = servico.lancar_notas(matricula, notas)
        print(f"Média: {aluno.media_ponderada():.2f} — Situação: {aluno.situacao()}")
    except ValueError as erro:
        print(f"Erro: {erro}")


def _remover(servico: ServicoNotas) -> None:
    matricula = input("Matrícula: ").strip()
    try:
        servico.remover_aluno(matricula)
        print("Aluno removido.")
    except ValueError as erro:
        print(f"Erro: {erro}")


def _imprimir_tabela(alunos) -> None:
    if not alunos:
        print("Nenhum aluno cadastrado.")
        return
    print(f"{'Matrícula':<12}{'Nome':<20}{'Média':<8}{'Situação':<10}")
    for aluno in alunos:
        if len(aluno.notas) == 3:
            print(
                f"{aluno.matricula:<12}{aluno.nome:<20}"
                f"{aluno.media_ponderada():<8.2f}{aluno.situacao():<10}"
            )
        else:
            print(f"{aluno.matricula:<12}{aluno.nome:<20}{'—':<8}{'sem notas':<10}")
