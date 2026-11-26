"""
Pacote Models - Sistema de Inspeção de Segurança (Orientado a Objetos)
"""

from .equipamento import Equipamento, Extintor, SensorFumaca
from .setor import Setor
from .sistema_inspecao import SistemaInspecao

__all__ = [
    "Equipamento",
    "Extintor",
    "SensorFumaca",
    "Setor",
    "SistemaInspecao",
]
