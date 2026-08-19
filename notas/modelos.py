"""Modelos de dados do sistema de notas."""
from dataclasses import dataclass, field

PESOS = (3, 3, 4)


@dataclass
class Aluno:
    """Representa um aluno cadastrado na disciplina."""

    matricula: str
    nome: str
    notas: list[float] = field(default_factory=list)

    def media_ponderada(self) -> float:
        """Calcula a média ponderada das 3 avaliações (pesos 3, 3, 4)."""
        if len(self.notas) != 3:
            raise ValueError("são necessárias exatamente 3 notas para calcular a média")
        soma = sum(nota * peso for nota, peso in zip(self.notas, PESOS))
        return soma / sum(PESOS)

    def situacao(self) -> str:
        """Classifica o aluno conforme a média ponderada.

        >= 7: aprovado · >= 5: exame · < 5: reprovado
        """
        media = self.media_ponderada()
        if media >= 7:
            return "aprovado"
        if media >= 5:
            return "exame"
        return "reprovado"
