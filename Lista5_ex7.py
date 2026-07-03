soma = 0
quantidade = 0

maior = 0
menor = 0

while True:

    numero = int(input("Digite um numero: "))
    soma += numero
    quantidade += 1

    if quantidade == 1:
        maior = numero
        menor = numero

    if numero > maior:
        maior = numero

    if numero < menor:
        menor = numero

    continuar = input("Continuar? (s/n): ")

    if continuar == "n":
        break

print("Media:", soma / quantidade)
print("Maior:", maior)
print("Menor:", menor)