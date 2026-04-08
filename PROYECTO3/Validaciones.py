#Se importa la informacion del archivo Datos basicos para trabajar sobre ellos
import Datos_basicos

# Con est ecodigo se valida la informacion de acceso del usuario
#Se pide la informacion de acceso al usuario
#Se realiza el control de acceso comparando las credenciales de usuario ingresado con las credenciales registradas. Tiene 3 intentos de acceso

def login():
    acceso = False
    while Datos_basicos.intento > 0:
        usuario_ingresado = input("Ingrese su usuario: ")
        try:
            password_ingresada = int(input("Ingrese la clave: "))
        except ValueError:
            print("La clave debe ser numerica")
            continue
        for usuario in Datos_basicos.usuarios:
            if (usuario ["usuario"] == usuario_ingresado and usuario ["password"] == password_ingresada):
            
                print("Bienvenido al sistema", usuario_ingresado)
                print("_" * 30)
                acceso = True
                break
        if acceso:
            break
        else:
            Datos_basicos.intento -= 1
            print(f"Intentos restantes: {Datos_basicos.intento}")
            
    if not acceso:
            print("Accedo denegado!, favor ingrese credenciales correctas")
            return acceso
