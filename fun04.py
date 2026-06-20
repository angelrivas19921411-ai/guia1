def recomendacion_clima(temperatura):
    if temperatura < 15:
        return "Abrígate bien"
    elif temperatura <= 25:
        return "Clima agradable"
    else:
        return "Hace calor, usa protector solar"

temperatura = float(input("Temperatura en °C: "))

print(recomendacion_clima(temperatura))