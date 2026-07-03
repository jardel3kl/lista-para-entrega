def celsius(c):
    return (c * 9/5) + 32

def metros(m):
    return m * 100

opcao = 0

while opcao != 3:

    print("1 - Celsius para Fahrenheit")
    print("2 - Metros para Centimetros")
    print("3 - Sair")

    opcao = int(input("Escolha uma opcao: "))

    if opcao == 1:
        c = float(input("Digite a temperatura em Celsius: "))
        print("Fahrenheit:", celsius(c))

    elif opcao == 2:
        m = float(input("Digite os metros: "))
        print("Centimetros:", metros(m))

    elif opcao == 3:
        print("Programa encerrado.")

    else:
        print("Opcao invalida.")