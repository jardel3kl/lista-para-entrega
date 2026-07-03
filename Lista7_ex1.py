nomes = []
medias = []

i = 0

while i < 5:
    nome = input("Digite o nome: ")
    media = float(input("Digite a media: "))

    nomes.append(nome)
    medias.append(media)

    i += 1

soma = 0

for media in medias:
    soma = soma + media

mediaGeral = soma / 5

acima = 0

i = 0

while i < 5:
    print(nomes[i], "-", medias[i])

    if medias[i] > mediaGeral:
        acima += 1

    i += 1

print("Media geral:", mediaGeral)
print("Alunos acima da media:", acima)