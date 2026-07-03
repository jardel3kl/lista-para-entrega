# 11. Elabore um algoritmo para fazer a conversão de graus fahrenheit (º F) para
# graus celsius (º C). A fórmula para conversão é: c= 5/9 * (f-32)

fahrenheit = int(input("Escreva fahrenheit: "))

conversao = fahrenheit - 32
conversao = conversao * 5
conversao = conversao / 9

print(conversao)
