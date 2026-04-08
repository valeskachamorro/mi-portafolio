#Se importa la informacion del archivo Datos basicos para trabajar sobre ellos
import Datos_basicos
import Funciones_utiles

def Menu():
    while True:
        print("\n------ MENU--------")
        print(" 1.Agregar un nuevo producto\n 2.Eliminar un producto\n 3.Modificar información del producto\n 4.Buscar producto por su nombre\n 5.Mostar todos los productos\n 6.Salir")
        print("¿Que acción deseas realizar? ")

        #Se solicita al usuario ingresar la opcion
        opcion =int(input("\nIngresa un número del 1 al 6: "))

        if opcion == 1:
            print("\nAgregar un nuevo producto")
            Funciones_utiles.agregar_producto()

        elif opcion == 2:
            print("Eliminar un producto")
            Funciones_utiles.eliminar_producto()

        elif opcion == 3:
            print("Modificar información del producto")
            Funciones_utiles.modificar_datos()

        elif opcion == 4:
            Funciones_utiles.buscar_producto()

        elif opcion == 5:
            Funciones_utiles.mostrar_info()

        #Si el usuario elige la opcion 6, sale del sistema Menu
        elif opcion == 6:
            print("Saliendo del sistema")
            break

        else:
            print("Opcion no válida. Ingrese una opción correcta")
