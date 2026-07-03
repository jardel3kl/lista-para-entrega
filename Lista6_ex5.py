A = []
B = []

i = 0

while i < 6:
    numero = float(input("Digite um numero para A: "))
    A.append(numero)
    i += 1

i = 0

while i < 6:
    numero = float(input("Digite um numero para B: "))
    B.append(numero)
    i += 1

i = 0

while i < 6:
    A[i] = A[i] + B[i]
    i += 1

print("Lista A:")

for numero in A:
    print(numero)