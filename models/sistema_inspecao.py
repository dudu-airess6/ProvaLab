"""
Módulo SistemaInspecao - Gerenciador central do sistema e regras de negócio.
"""

from pathlib import Path
from typing import List
from .setor import Setor
from .equipamento import Extintor, SensorFumaca


def ler_inteiro_valido(mensagem: str) -> int:
    """
    Lê uma entrada do usuário e garante um inteiro >= 0 usando try/except (Aula 07).
    """
    while True:
        try:
            valor = int(input(mensagem).strip())
            if valor >= 0:
                return valor
            print("Entrada inválida! Digite um número inteiro maior ou igual a zero.")
        except ValueError:
            print("Entrada inválida! Digite apenas números inteiros (ex: 0, 1, 2...).")


def ler_confirmacao(mensagem: str) -> bool:
    """Lê uma resposta binária aceitando apenas s ou n."""
    while True:
        resposta = input(mensagem).strip().lower()
        if resposta in ("s", "sim"):
            return True
        if resposta in ("n", "nao", "não"):
            return False
        print("Entrada inválida! Digite 's' para aprovado ou 'n' para reprovado.")


class SistemaInspecao:
    """Classe gerenciadora do sistema de inspeções de segurança."""

    def __init__(self):
        self.setores: List[Setor] = []

    def cadastrar_setor(self):
        """Cadastra um novo setor com seus equipamentos e realiza a inspeção."""
        print("\n--- [1] CRIAR E INSPECCIONAR SETOR ---")
        nome_bruto = input("Insira o nome do setor: ").strip()
        if not nome_bruto:
            print("Nome de setor inválido!")
            return

        # Verifica se setor já existe
        if any(s.nome.lower() == nome_bruto.lower() for s in self.setores):
            print(f"O Setor '{nome_bruto}' já está cadastrado!")
            return

        extintores_qtd = ler_inteiro_valido(f"Quantidade de extintores no Setor {nome_bruto}: ")
        sensores_qtd = ler_inteiro_valido(f"Quantidade de sensores no Setor {nome_bruto}: ")

        # Regra de Negócio: Exige pelo menos 1 equipamento
        if extintores_qtd == 0 and sensores_qtd == 0:
            print(f"\nErro: O 'Setor {nome_bruto}' deve possuir pelo menos 1 equipamento (extintor ou sensor).")
            print("Cadastro do setor cancelado.")
            return

        setor = Setor(nome_bruto)

        print(f"\n-> Iniciando inspeção do Setor {setor.nome}...")

        for j in range(1, extintores_qtd + 1):
            status_ok = ler_confirmacao(f"  O extintor {j} foi testado? (s/n): ")
            setor.adicionar_equipamento(Extintor(j, status_ok))

        for k in range(1, sensores_qtd + 1):
            status_ok = ler_confirmacao(f"  O sensor {k} foi testado? (s/n): ")
            setor.adicionar_equipamento(SensorFumaca(k, status_ok))

        self.setores.append(setor)
        print(f"\nSetor '{setor.nome}' inspecionado e cadastrado com sucesso!")

    def excluir_setor(self):
        """Exclui um setor cadastrado pelo nome (correspondência parcial)."""
        print("\n--- [2] EXCLUIR SETOR ---")
        if not self.setores:
            print("Nenhum setor cadastrado no sistema!")
            return

        termo = input("Insira o nome do setor a ser excluído: ").strip().lower()
        if not termo:
            print("❌ Nome inválido!")
            return

        setores_manter = [s for s in self.setores if termo not in s.nome.lower()]
        removidos = len(self.setores) - len(setores_manter)

        if removidos > 0:
            self.setores = setores_manter
            print(f"\nSetor(es) contendo '{termo}' excluído(s) com sucesso! ({removidos} setor(es) removido(s))")
        else:
            print(f"\nNenhum setor encontrado com o termo '{termo}'.")

    def exibir_relatorio_falhas(self):
        """Exibe o relatório de falhas contendo equipamentos reprovados/não verificados."""
        print("\n" + self.gerar_relatorio_falhas())

    def gerar_relatorio_falhas(self) -> str:
        """Monta o relatório de falhas em texto para exibição ou gravação."""
        total_equip = sum(len(s.equipamentos) for s in self.setores)
        linhas = [
            "=" * 55,
            f"RELATÓRIO DE FALHAS: {total_equip} EQUIPAMENTOS INSPECIONADOS NO TOTAL",
            "=" * 55,
        ]

        if not self.setores:
            linhas.append("Nenhum setor cadastrado no sistema até o momento.")
            return "\n".join(linhas)

        falhas_encontradas = []
        for s in self.setores:
            for eq in s.equipamentos:
                if not eq.testado:
                    falhas_encontradas.append((s.nome, eq))

        if falhas_encontradas:
            linhas.extend([
                "",
                f"--- DETECTADAS {len(falhas_encontradas)} FALHAS DE SEGURANÇA ---",
            ])
            for i, (nome_setor, eq) in enumerate(falhas_encontradas, start=1):
                linhas.append(f"{i}. Setor {nome_setor} | {eq}")
        else:
            linhas.extend(["", "TODOS OS EQUIPAMENTOS ESTÃO EM CONFORMIDADE (OK)."])
        return "\n".join(linhas)

    def salvar_relatorio_falhas(self):
        """Salva o relatório no diretório principal do projeto."""
        caminho = Path(__file__).resolve().parent.parent / "relatorio_falhas.txt"
        try:
            caminho.write_text(self.gerar_relatorio_falhas(), encoding="utf-8")
        except OSError as erro:
            print(f"Não foi possível salvar o relatório: {erro}")
            return
        print(f"Relatório salvo em: {caminho}")

    def buscar_setor(self):
        """Busca e exibe todos os equipamentos de um setor específico."""
        print("\n--- [4] BUSCAR SETOR ESPECÍFICO ---")
        if not self.setores:
            print("Nenhum setor cadastrado no sistema!")
            return

        termo = input("Insira o nome do setor para busca: ").strip().lower()
        if not termo:
            print("Nome inválido!")
            return

        encontrados = [s for s in self.setores if termo in s.nome.lower()]

        if encontrados:
            for s in encontrados:
                print(f"\n--- REGISTROS DO SETOR '{s.nome.upper()}' ({len(s.equipamentos)} itens) ---")
                for i, eq in enumerate(s.equipamentos, start=1):
                    print(f"  {i}. Setor {s.nome} | {eq}")
        else:
            print(f"\nNenhum registro encontrado para o termo '{termo}'.")

    def listar_setores(self):
        """Lista todos os setores únicos cadastrados no sistema."""
        print("\n--- [5] LISTAR SETORES CADASTRADOS ---")
        if not self.setores:
            print("Nenhum setor cadastrado no sistema!")
            return

        print(f"\nTotal de setores cadastrados: {len(self.setores)}")
        for i, s in enumerate(self.setores, start=1):
            status_falha = "Possui Falhas" if s.possui_falhas() else "OK"
            print(f"{i}. Setor {s.nome} - {len(s.equipamentos)} equipamentos ({status_falha})")

    def reinspecionar_equipamento(self):
        """Atualiza o resultado da inspeção de um equipamento cadastrado."""
        print("\n--- [6] REINSPECIONAR EQUIPAMENTO ---")
        if not self.setores:
            print("Nenhum setor cadastrado no sistema!")
            return

        nome_setor = input("Insira o nome exato do setor: ").strip().lower()
        setor = next((s for s in self.setores if s.nome.lower() == nome_setor), None)
        if setor is None:
            print("Setor não encontrado.")
            return
        if not setor.equipamentos:
            print(f"O setor '{setor.nome}' não possui equipamentos.")
            return

        while True:
            tipo = input("Tipo de equipamento (1 - Extintor, 2 - Sensor de fumaça): ").strip()
            if tipo == "1":
                equipamentos = [eq for eq in setor.equipamentos if isinstance(eq, Extintor)]
                nome_tipo = "extintor"
                break
            if tipo == "2":
                equipamentos = [eq for eq in setor.equipamentos if isinstance(eq, SensorFumaca)]
                nome_tipo = "sensor"
                break
            print("Opção inválida! Digite 1 para extintor ou 2 para sensor.")

        if not equipamentos:
            print(f"O setor '{setor.nome}' não possui {nome_tipo} cadastrado.")
            return

        for equipamento in equipamentos:
            print(equipamento)

        while True:
            numero = ler_inteiro_valido(f"Número do {nome_tipo} para reinspecionar: ")
            equipamento = next((eq for eq in equipamentos if eq.numero == numero), None)
            if equipamento is not None:
                break
            print(f"Número de {nome_tipo} não encontrado no setor '{setor.nome}'.")

        equipamento.testado = ler_confirmacao("O equipamento passou na inspeção? (s/n): ")
        print(f"Resultado atualizado: {equipamento}")