def deposito(saldo, valor):
    return saldo + valor

def saque(saldo, valor):
    if valor > saldo:
        print("Saldo insuficiente.")
        return saldo
    return saldo - valor

saldo = 0

while True:

    print("1 - Ver Saldo")
    print("2 - Depositar")
    print("3 - Sacar")
    print("4 - Sair")

    opcao = int(input("Opcao: "))

    if opcao == 1:
        print("Saldo:", saldo)

    elif opcao == 2:
        valor = float(input("Valor: "))
        if valor >= 0:
            saldo = deposito(saldo, valor)
        else:
            print("Valor invalido.")

    elif opcao == 3:
        valor = float(input("Valor: "))
        if valor >= 0:
            saldo = saque(saldo, valor)
        else:
            print("Valor invalido.")

    elif opcao == 4:
        break

    else:
        print("Opcao invalida.")