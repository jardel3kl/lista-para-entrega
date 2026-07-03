i = 0

somaPos = 0
somaNeg = 0

qtdPos = 0
qtdNeg = 0

while i < 100:

    numero = int(input("Digite um numero: "))

    if numero >= 0:
        somaPos = somaPos + numero
        qtdPos += 1
    else:
        somaNeg = somaNeg + numero
        qtdNeg += 1

    i += 1

print("Soma dos positivos:", somaPos)
print("Quantidade de negativos:", qtdNeg)

if qtdPos > 0:
    print("Media dos positivos:", somaPos / qtdPos)

if qtdNeg > 0:
    print("Media dos negativos:", somaNeg / qtdNeg)

print("Diferenca entre positivos e negativos:", qtdPos - qtdNeg)