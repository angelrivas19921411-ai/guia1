def segundos_a_tiempo(segundos):
    horas = segundos // 3600
    segundos = segundos % 3600

    minutos = segundos // 60
    segundos = segundos % 60

    return f"{horas} horas, {minutos} minutos y {segundos} segundos"


cantidad = int(input("Ingrese los segundos: "))

print(segundos_a_tiempo(cantidad))