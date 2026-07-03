n = int(input("Quantos numeros? "))

i = 0
par = 0
impar = 0
qtdPar = 0
qtdImpar = 0

while i < n:
    numero = int(input("Digite um numero: "))

    if numero % 2 == 0:
        par = par + numero
        qtdPar += 1
    else:
        impar = impar + numero
        qtdImpar += 1

    i += 1

print("Soma dos pares:", par)
print("Quantidade de pares:", qtdPar)
print("Soma dos impares:", impar)
print("Quantidade de impares:", qtdImpar)