votos = [1,2,3,2,2,1,3,2,1,3,2,2,1,3,2,1,3,2,3,2]

ruim = 0
bom = 0
excelente = 0

for voto in votos:

    if voto == 1:
        ruim += 1

    elif voto == 2:
        bom += 1

    elif voto == 3:
        excelente += 1

pRuim = ruim * 100 / 20
pBom = bom * 100 / 20
pExcelente = excelente * 100 / 20

print("Ruim:", ruim, "-", pRuim, "%")
print("Bom:", bom, "-", pBom, "%")
print("Excelente:", excelente, "-", pExcelente, "%")

if ruim > bom and ruim > excelente:
    print("Avaliacao vencedora: Ruim")

elif bom > ruim and bom > excelente:
    print("Avaliacao vencedora: Bom")

else:
    print("Avaliacao vencedora: Excelente")