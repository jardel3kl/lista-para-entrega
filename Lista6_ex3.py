logica = []
programacao = []

i = 0

while i < 10:
    numero = int(input("Matricula de Logica: "))
    logica.append(numero)
    i += 1

i = 0

while i < 8:
    numero = int(input("Matricula de Programacao: "))
    programacao.append(numero)
    i += 1

print("Matriculas nas duas disciplinas:")

for numero in logica:
    if numero in programacao:
        print(numero)