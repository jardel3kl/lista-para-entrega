# 7. Fazer um algoritmo, que considerando três valores informados pelo usuário,
# mostrar se eles correspondem ou não aos comprimentos dos lados de um
# Instituto Federal de Mato Grosso do Sul
# Lista de Exercícios
# triângulo. Em caso positivo, mostrar se é um triângulo eqüilátero, isósceles ou
# escaleno.
# Obs:
# - O comprimento de cada lado de um triângulo é menor do que a soma dos
# comprimentos dos outros dois lados.
# - Triângulo Eqüilátero: tem os comprimentos dos três lados iguais.
# - Triângulo Isósceles – tem os comprimentos de dois lados iguais.
# - Triângulo Escaleno – tem os comprimentos de seus três lados diferentes.


lado1 = float(input("Digite o primeiro lado: "))
lado2 = float(input("Digite o segundo lado: "))
lado3 = float(input("Digite o terceiro lado: "))

if lado1 < lado2 + lado3 and lado2 < lado1 + lado3 and lado3 < lado1 + lado2:

    print("Forma um triangulo.")

    if lado1 == lado2 and lado2 == lado3:
        print("Triangulo Equilatero")
    elif lado1 == lado2 or lado1 == lado3 or lado2 == lado3:
        print("Triangulo Isosceles")
    else:
        print("Triangulo Escaleno")

else:
    print("Nao forma um triangulo.")