"""
Módulo Setor - Contém a classe Setor, agregando múltiplos equipamentos.
"""

from typing import List
from .equipamento import Equipamento


class Setor:
    """Classe que representa um setor inspecionado contendo equipamentos."""

    def __init__(self, nome: str):
        nome_normalizado = nome.strip()
        if not nome_normalizado:
            raise ValueError("O nome do setor não pode ser vazio.")
        self.nome = nome_normalizado
        self.equipamentos: List[Equipamento] = []

    def adicionar_equipamento(self, equipamento: Equipamento):
        self.equipamentos.append(equipamento)

    def possui_falhas(self) -> bool:
        """Retorna True se houver pelo menos um equipamento não aprovado/verificado."""
        return any(not eq.testado for eq in self.equipamentos)

    def obter_falhas(self) -> List[Equipamento]:
        return [eq for eq in self.equipamentos if not eq.testado]

    def __str__(self) -> str:
        return f"Setor {self.nome} ({len(self.equipamentos)} equipamentos)"