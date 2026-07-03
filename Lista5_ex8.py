i = 0

soma0 = 0
cont0 = 0

soma2 = 0
cont2 = 0

soma1 = 0
cont1 = 0

somaGeral = 0

while i < 100:

    nome = input("Nome: ")
    salario = float(input("Salario: "))
    filhos = int(input("Filhos: "))

    somaGeral += salario

    if filhos == 0:
        soma0 += salario
        cont0 += 1

    elif filhos == 1:
        soma1 += salario
        cont1 += 1

    elif filhos == 2:
        soma2 += salario
        cont2 += 1

    i += 1

if cont2 > 0:
    print("Media 2 filhos:", soma2 / cont2)

if cont0 > 0:
    print("Media sem filhos:", soma0 / cont0)

if cont1 > 0:
    print("Media 1 filho:", soma1 / cont1)

print("Media geral:", somaGeral / 100)