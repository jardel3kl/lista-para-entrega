def tempo(segundos):

    horas = segundos // 3600
    minutos = (segundos % 3600) // 60
    segundos = segundos % 60

    print(horas, "horas")
    print(minutos, "minutos")
    print(segundos, "segundos")

s = int(input("Digite os segundos: "))

tempo(s)