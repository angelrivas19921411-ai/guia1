def calcular_imc(peso, altura):
    imc = peso / (altura ** 2)

    if imc < 18.5:
        estado = "Bajo peso"
    elif imc < 25:
        estado = "Normal"
    elif imc < 30:
        estado = "Sobrepeso"
    else:
        estado = "Obesidad"

    return imc, estado


peso = float(input("Peso (kg): "))
altura = float(input("Altura (m): "))

imc, estado = calcular_imc(peso, altura)

print("IMC:", round(imc, 2))
print("Clasificación:", estado)