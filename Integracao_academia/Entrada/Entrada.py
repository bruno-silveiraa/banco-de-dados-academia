# Funcoes auxiliares usadas por todas as classes de menu


def mostrar(titulo, itens):
    print(f"\n{titulo}")
    if not itens:
        print("  (nenhum registro)")
    for item in itens:
        print(f"  {item}")

def ler_int(msg):
    while True:
        try:
            return int(input(msg))
        except ValueError:
            print("Digite um numero inteiro.")


def ler_float(msg):
    while True:
        try:
            return float(input(msg).replace(",", "."))
        except ValueError:
            print("Digite um numero (ex.: 90.90).")


def ler_novo(msg, atual):
    valor = input(f"{msg} [{atual}]: ").strip()
    return valor if valor else atual


def confirmar(msg):
    return input(f"{msg} (s/n): ").strip().lower() == "s"


def executar_menu(menu, acoes):
    while True:
        print(menu)
        escolha = input("Escolha uma opcao: ").strip()
        if escolha == "0":
            break
        acao = acoes.get(escolha)
        if acao is None:
            print("Opcao invalida.")
        else:
            acao()