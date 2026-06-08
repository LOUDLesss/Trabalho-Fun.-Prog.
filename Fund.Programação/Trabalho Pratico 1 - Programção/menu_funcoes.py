# ============================================
#   SISTEMA DE GERENCIAMENTO DE VETOR
# ============================================

from funcoes import *

def main():
    exibir_menu()
    while True:
        opcao = input("Escolha uma opção: ").strip() # metodo de formatar string para retirar os espaços em branco

        if opcao == "1":
            inicializar_vetor()
        elif opcao == "2":
            adicionar_elemento()
        elif opcao == "3":
            remover_elemento()
        elif opcao == "4":
            buscar_elemento()
        elif opcao == "5":
            listar_vetor()
        elif opcao == "6":
            print("\n Encerrando o sistema. Até logo!\n")
            break
        else:
            print(" Opção inválida. Escolha entre 1 e 6.")


if __name__ == "__main__":
    main()