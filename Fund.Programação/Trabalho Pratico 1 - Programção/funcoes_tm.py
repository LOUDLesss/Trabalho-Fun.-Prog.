vetor = []
tamanho_maximo = 0
inicializado = False


def inicializar_vetor():
    global vetor, tamanho_maximo, inicializado
    try:
        tamanho = int(input("Digite o tamanho máximo do vetor: "))
        if tamanho <= 0:
            print(" O tamanho deve ser maior que zero.")
            return
        vetor = []
        tamanho_maximo = tamanho
        inicializado = True
        print(f" Vetor inicializado com tamanho máximo de {tamanho} elementos.")
    except ValueError:
        print(" Valor inválido. Digite um número inteiro.")


def adicionar_elemento():
    if not inicializado:
        print("  Vetor não inicializado. Use a opção 1 primeiro.")
        return
    if len(vetor) >= tamanho_maximo:
        print(f"Vetor cheio! Capacidade máxima: {tamanho_maximo} elementos.")
        return
    try:
        elemento = int(input("Digite o elemento a adicionar: "))
        vetor.append(elemento)
    except ValueError:
        print("Valor inválido. Digite um número inteiro.")


def remover_elemento():
    if not inicializado:
        print("  Vetor não inicializado. Use a opção 1 primeiro.")
        return
    if len(vetor) == 0:
        print("O vetor está vazio. Nada a remover.")
        return
    try:
        elemento = int(input("Digite o elemento a remover: "))
        if elemento in vetor:
            vetor.remove(elemento)
            print(f" Elemento {elemento} removido. Vetor: {vetor}")
        else:
            print(f" Elemento {elemento} não encontrado no vetor.")
    except ValueError:
        print(" Valor inválido. Digite um número inteiro.")


def buscar_elemento():
    if not inicializado:
        print("  Vetor não inicializado. Use a opção 1 primeiro.")
        return
    if len(vetor) == 0:
        print(" O vetor está vazio. Nada a buscar.")
        return
    try:
        elemento = int(input("Digite o elemento a buscar: "))
        if elemento in vetor:
            indices = [i for i, x in enumerate(vetor) if x == elemento]
            print(f" Elemento {elemento} encontrado no(s) índice(s): {indices}")
        else:
            print(f" Elemento {elemento} não encontrado no vetor.")
    except ValueError:
        print(" Valor inválido. Digite um número inteiro.")


def listar_vetor():
    if not inicializado:
        print(" Vetor não inicializado. Use a opção 1 primeiro.")
        return
    if len(vetor) == 0:
        print(" O vetor está vazio.")
    else:
        print(f"\n Vetor ({len(vetor)}/{tamanho_maximo} elementos):")
        print("  Índice | Valor")
        print("  -------+------")
        for i, val in enumerate(vetor):
            print(f"    {i:3}  |  {val}")
    print()


def exibir_menu():
    print("\n" + "=" * 40)
    print("   SISTEMA DE GERENCIAMENTO DE VETOR")
    print("=" * 40)
    print("  1. Inicializar vetor")
    print("  2. Adicionar elemento ao vetor")
    print("  3. Remover elemento do vetor")
    print("  4. Buscar elemento no vetor")
    print("  5. Listar o vetor")
    print("  6. Sair")
    print("=" * 40)
