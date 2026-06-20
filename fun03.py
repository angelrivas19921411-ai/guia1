def es_contrasena_segura(contrasena):
    if len(contrasena) >= 8:
        return True
    else:
        return False

clave = input("Ingrese una contraseña: ")

if es_contrasena_segura(clave):
    print("Contraseña segura")
else:
    print("Contraseña insegura")