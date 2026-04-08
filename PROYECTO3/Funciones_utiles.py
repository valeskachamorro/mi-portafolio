#Se importa la informacion del archivo Datos basicos para trabajar sobre ellos
import Datos_basicos

#Se definene las funciones del programa:
#A traves de esta funcion el sistema muestra los productos disponibles al usuario
def mostrar_info():
    print("Los Productos disponibles son: ")
    for id_producto, datos in Datos_basicos.productos.items():
        print(f"Producto: {datos['nombre']} ")
        print(f"Precio: ${datos['precio']}")
        print(f"Stock: {datos['stock']}")

#A traves esta funcion el sistema se agrega un nuevo producto al inventario
#Se solicitan los datos del nuevo producto al usuario y se agregan al diccionario
def agregar_producto():
        nuevo_nombre = input("Ingrese el nombre del producto: ")
        nuevo_precio = int(input("Ingrese precio del producto: $"))
        nuevo_stock = int(input("Ingrese el Stock del producto: "))

        #Se indica al sistema leer el nombre ingresado en minuscula para que no exista inconsistencia
        nuevo_nombre = nuevo_nombre.lower()
        if nuevo_nombre in Datos_basicos.nombres_productos:
            print("El producto ya existe!")

        #Se crea automaticamente el id del nuevo producto (len cuanta cuantos id existen, a esto se le suma 1, :03 indica la cantidad de digitos que debe contener y d indica que son numeros enteros)
        nuevo_id = f"P{len(Datos_basicos.productos)+1:03d}"

        #Se agrega el nuevo producto al diccionario.
        Datos_basicos.productos[nuevo_id]= {
        "nombre":nuevo_nombre,
        "precio":nuevo_precio,
        "stock":nuevo_stock
        }
        Datos_basicos.nombres_productos.add(nuevo_nombre)
        print(f"\nProducto {nuevo_nombre} agregado con ID {nuevo_id}\n")

#A tarves de esta funcion el sistema elimina un producto
#Se solicita al usurio el codigo del producto y se elimina del diccionario
def eliminar_producto():
        codigo = input("Ingrese el codigo del producto que desea eliminar: ")
        if codigo in Datos_basicos.productos:
            producto_eliminado = Datos_basicos.productos.pop(codigo)
            print("Producto eliminado: ",producto_eliminado)
        else:
            print("El codigo no existe")

#A traves de esta funcion el sistema permite modificar los datos de un prroducto
#Se solicita al usuario el dato que desea modificar y postariormente el dato nuevo
def modificar_datos():
        print("1.Nombre\n 2.Precio\n 3.Stock")
        nueva_opcion = int(input("Ingrese la opcion que desea modificar: "))

        #Con esta opcion modifica el nombre del producto
        if nueva_opcion == 1:
            id_ingresado = input("Ingrese id del producto: ")
            nombre_ingresado = input("Ingrese el nuevo nombre del producto: ")
            Datos_basicos.productos[id_ingresado]["nombre"] = nombre_ingresado
            print(f"El nuevo nombre del producto {id_ingresado} es: ",nombre_ingresado)
        #con esta opcion modifica el precio del producto
        elif nueva_opcion == 2:
            id_ingresado2 = input("Ingrese id del producto: ")
            precio_ingresado = int(input("Ingrese el nuevo precio del producto: "))
            Datos_basicos.productos[id_ingresado2]["precio"] = precio_ingresado
            print(f"El nuevo precio del producto {id_ingresado2} es: ",precio_ingresado)
        #Con esta opcion modifica el stock del producto
        elif nueva_opcion == 3:
            id_ingresado3 = input("Ingrese id del producto: ")
            stock_ingresado = int(input("Ingrese el nuevo stock del producto: "))
            Datos_basicos.productos[id_ingresado3]["stock"] = stock_ingresado
            print(f"El nuevo Stock del producto {id_ingresado3} es: ",stock_ingresado)

        else:
            print("Opcion no válida")

#A traves de esta funcion el sistema permite buscar un producto por su nombre
#Se solicita al usuario que ingrese el nombre para realizar la busqueda
def buscar_producto():
        producto_buscado = input("Ingrese el nombre del producto que busca: ")
        producto_buscado = producto_buscado.lower()

        encontrado = False
        for datos in Datos_basicos.productos.values():
            if datos["nombre"].lower() == producto_buscado:
                print(f"El producto es: {datos['nombre']} / {datos['precio']} / {datos['stock']}")
                encontrado = True

        if not encontrado:
                print("No se encontraron productos con el nombre")


