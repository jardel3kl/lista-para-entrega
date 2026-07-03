def perfeito(numero):
    soma = 0
    i = 1

    while i < numero:
        if numero % i == 0:
            soma = soma + i
        i += 1

    if soma == numero:
        return 1
    else:
        return 0

n = int(input("Digite um numero: "))

print(perfeito(n))