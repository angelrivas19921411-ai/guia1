def edad_perro(edad):
    if edad == 1:
        return 15
    elif edad == 2:
        return 24
    elif edad > 2:
        return 24 + (edad - 2) * 5
    else:
        return 0

edad = int(input("Edad del perro en años humanos: "))

print("Edad en años de perro:", edad_perro(edad))