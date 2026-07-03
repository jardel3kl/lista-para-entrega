def verificar(numero):
    if numero >= 0:
        return 1
    else:
        return 0

n = int(input("Digite um numero: "))
print(verificar(n))