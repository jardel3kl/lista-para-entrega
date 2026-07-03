soma2 = 0
qtd2 = 0

soma1 = 0
qtd1 = 0

soma0 = 0
qtd0 = 0

somaGeral = 0
qtdGeral = 0

continuar = "s"

while continuar == "s":

    nome = input("Nome: ")
    salario = float(input("Salario: "))
    filhos = int(input("Numero de filhos: "))

    somaGeral += salario
    qtdGeral += 1

    if filhos == 2:
        soma2 += salario
        qtd2 += 1

    elif filhos == 1:
        soma1 += salario
        qtd1 += 1

    elif filhos == 0:
        soma0 += salario
        qtd0 += 1

    continuar = input("Deseja continuar? (s/n): ")

if qtd2 > 0:
    print("Media de quem tem 2 filhos:", soma2 / qtd2)

if qtd0 > 0:
    print("Media de quem nao tem filhos:", soma0 / qtd0)

if qtd1 > 0 and qtd2 > 0:
    if (soma1 / qtd1) > (soma2 / qtd2):
        print("A media de quem tem 1 filho e maior.")
    else:
        print("A media de quem tem 2 filhos e maior.")

print("Media geral:", somaGeral / qtdGeral)