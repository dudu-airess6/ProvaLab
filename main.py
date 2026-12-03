"""
Programa Principal - Sistema de Inspeção de Segurança (POO)
Gerencia o menu interativo chamando a classe gerenciadora SistemaInspecao.
"""

from models import SistemaInspecao


def main():
    sistema = SistemaInspecao()

    while True:
        print("\n=================================================")
        print("SISTEMA DE INSPEÇÃO DE SEGURANÇA (POO)")
        print("=================================================")
        print("1 - Criar setor")
        print("2 - Excluir setor")
        print("3 - Exibir relatório de falhas")
        print("4 - Buscar setor específico")
        print("5 - Listar setores cadastrados")
        print("6 - Reinspecionar equipamento")
        print("7 - Salvar relatório de falhas em TXT")
        print("0 - Sair")
        print("=================================================")

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            sistema.cadastrar_setor()
        elif opcao == "2":
            sistema.excluir_setor()
        elif opcao == "3":
            sistema.exibir_relatorio_falhas()
        elif opcao == "4":
            sistema.buscar_setor()
        elif opcao == "5":
            sistema.listar_setores()
        elif opcao == "6":
            sistema.reinspecionar_equipamento()
        elif opcao == "7":
            sistema.salvar_relatorio_falhas()
        elif opcao == "0":
            print("\nSaindo do sistema... Até logo!")
            break
        else:
            print("\nOpção inválida! Tente novamente.")


if __name__ == "__main__":
    main()