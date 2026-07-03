lista = []

i = 0

while i < 8:
    numero = int(input("Digite um numero: "))
    lista.append(numero)
    i += 1

print("Multiplos de 2:")
for numero in lista:
    if numero % 2 == 0:
        print(numero)

print("Multiplos de 3:")
for numero in lista:
    if numero % 3 == 0:
        print(numero)