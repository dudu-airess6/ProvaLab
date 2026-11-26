"""
Módulo Equipamento - Contém as classes da hierarquia de equipamentos de segurança.
Aplica Herança, Abstração e Polimorfismo (Aula POO).
"""


class Equipamento:
    """Classe base para equipamentos de segurança."""

    def __init__(self, numero: int, testado: bool):
        self.numero = numero
        self.testado = testado

    def status_formatado(self) -> str:
        raise NotImplementedError("Subclasses devem implementar status_formatado()")

    def __str__(self) -> str:
        return f"#{self.numero:02d} | Status: {self.status_formatado()}"


class Extintor(Equipamento):
    """Classe que representa um Extintor de Incêndio."""

    def status_formatado(self) -> str:
        return "APROVADO" if self.testado else "REPROVADO"

    def __str__(self) -> str:
        return f"Extintor #{self.numero:02d} | Status: {self.status_formatado()}"


class SensorFumaca(Equipamento):
    """Classe que representa um Sensor de Fumaça."""

    def status_formatado(self) -> str:
        return "VERIFICADO" if self.testado else "NÃO VERIFICADO"

    def __str__(self) -> str:
        return f"Sensor Fumaça #{self.numero:02d} | Status: {self.status_formatado()}"
