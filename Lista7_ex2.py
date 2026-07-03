movimentacoes = []

while True:

    valor = float(input("Digite o valor (0 para sair): "))

    if valor == 0:
        break

    movimentacoes.append(valor)

receita = 0
despesa = 0

for valor in movimentacoes:

    if valor > 0:
        receita = receita + valor
    else:
        despesa = despesa + valor

saldo = receita + despesa

print("Total arrecadado:", receita)
print("Total gasto:", despesa)
print("Saldo:", saldo)

if saldo >= 0:
    print("Lucro")
else:
    print("Prejuizo")