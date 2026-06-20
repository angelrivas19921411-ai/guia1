def calcular_propina(monto, porcentaje):
    return monto * porcentaje / 100

monto = float(input("Monto de la cuenta: "))
porcentaje = float(input("Porcentaje de propina: "))

propina = calcular_propina(monto, porcentaje)

print("Propina: $", round(propina, 2))
print("Total a pagar: $", round(monto + propina, 2))