def obtener_calificacion(nota):
    if nota >= 9:
        return "Sobresaliente"
    elif nota >= 8:
        return "Muy Bueno"
    elif nota >= 7:
        return "Bueno"
    elif nota >= 6:
        return "Aprobado"
    else:
        return "Reprobado"


nota = float(input("Ingrese la nota: "))

print(obtener_calificacion(nota))