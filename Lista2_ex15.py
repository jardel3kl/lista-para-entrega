# 15. Faça um algoritmo que receba três notas de um aluno, calcule e mostre a média
# aritmética e a mensagem que segue a tabela abaixo. Para alunos de exame,
# calcule e mostre a nota mínima a ser tirada no exame para que o aluno obtenha
# aprovação, considerando que a média no exame é 6,0.

nota = 0
media = 0
i = 0

while i < 3:
    nota = float(input("Escreva a nota: "))
    media = media + nota
    i += 1

media = media / 3

print("Media:", media)

if media >= 0 and media < 3:
    print("Reprovado")

elif media >= 3 and media < 7:
    print("Exame")

    notaExame = 12 - media

    print("Precisa tirar:", notaExame)

elif media >= 7 and media <= 10:
    print("Aprovado")

else:
    print("Erro...")