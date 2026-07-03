# 14. Faça um algoritmo que receba três notas, calcule e mostre a média e o conceito
# que segue a tabela abaixo:
# Média Ponderada Conceito
# 8,0 |⎯| 10,0 A
# 7,0 |⎯ 8,0 B
# 6,0 |⎯ 7,0 C
# 5,0 |⎯ 6,0 D
# 0,0 |⎯ 5,0 E

nota = 0 
media = 0
i = 0

while i < 3:
    nota = float(input("Escreva a nota: "))
    media = media + nota 

    i += 1
    
media = media / 3


if media >= 8 and media <= 10:
        print("A")
elif media >= 7 and media < 8:
        print("B")
elif media >= 6 and media < 7:
        print("C")
elif media >= 5 and media < 6:
        print("D")
elif media >= 0 and media < 5:
        print("E")
else:
    print("error...")