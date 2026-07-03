lista = []

i = 0

while i < 6:
    numero = int(input("Digite um numero: "))
    lista.append(numero)
    i += 1

par = 0
impar = 0

print("Numeros pares:")
for numero in lista:
    if numero % 2 == 0:
        print(numero)
        par += 1

print("Quantidade de pares:", par)

print("Numeros impares:")
for numero in lista:
    if numero % 2 != 0:
        print(numero)
        impar += 1

print("Quantidade de impares:", impar)