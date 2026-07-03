A = []

i = 0

while i < 8:
    numero = int(input("Digite um numero: "))
    A.append(numero)
    i += 1

maior = A[0]

i = 1

while i < 8:
    if A[i] > maior:
        maior = A[i]
    i += 1

print("Maior valor:", maior)