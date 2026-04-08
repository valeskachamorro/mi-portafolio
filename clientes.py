from clientes import ClienteCorporativo, ClientePremium, ClienteRegular  #desde el archivo clientes se importan los tipos de clientes
import tkinter as tk  #se importa tkinter para utilizar la interfaz
from tkinter import messagebox, ttk  #se importa messagebox este modulo para el formato necesario, y ttk para dar lista desplegable
from repositorio import cargar_clientes, guardar_en_json #se importa la informacion desde el archivo repositorio
from validaciones import (
    validar_nombre_apellido,
    validar_telefono,
    validar_email
)  # se importan las validaciones para el fiormulario de ingreso de cleinte nuevo desde el archivo validaciones
#se agrega control de acceso con dos tipos de usuarios, unos que solo visualiza la info y otro que puede realizar modificaciones a los datos del cliente
USUARIOS = {
    "admin": {"password": "1234", "rol": "admin"},
    "visor": {"password": "1234", "rol": "visor"}
}

usuario_actual = None
rol_actual = None

#se cargan los datos del los clintes desde el repositorio
clientes = cargar_clientes()
indice_modificacion = None      #esto nos permite modificar la informacion de un cliente "pisando la anterior"
#--------------------------------FUNCIONES------------------------------------
#funcion de acceso al sistema
def login():
    global usuario_actual, rol_actual

    username = entry_usuario.get()
    password = entry_password.get()

    if username in USUARIOS and USUARIOS[username]["password"] == password:     #validacion de los datos de acceso
        usuario_actual = username
        rol_actual = USUARIOS[username]["rol"]
        ventana_login.destroy()
        iniciar_app()
    else:
        messagebox.showerror("Error", "Usuario o contraseña incorrectos")   #mensaje de error si los datos no son correctos
#funcion para iniciar el sistema
def iniciar_app():
    global root                                       #global lo utilizamos para indicar al sistema que "root" es una variable que puedo usar en otra parte del codigo y no esta "amarrada" a la funcion
    global listbox, entry_nombre, entry_apellido, entry_telefono
    global entry_direccion, entry_email, tipo_cliente_var
    global entry_buscar, frame_formulario, btn_guardar, btn_cancelar
    global indice_modificacion

    root = tk.Tk()                    #se crea la ventana principal del sistema
    root.title(f"Gestión de Clientes - Usuario: {usuario_actual} ({rol_actual})")  #se definen datos de la ventana
    root.geometry("900x450")           #se define el tamaño de la ventana

#con esta funcion se muestran los clientes en el listbox
    def mostrar_clientes(lista=None):
        listbox.delete(0, tk.END)
        if lista is None:
            lista = clientes
        for c in lista:
            linea = (
                c.tipo().ljust(23) + " | " +   #(23) + "" permite dar un ancho constante al campo para que quede visualmente ordenado
                c.nombre.ljust(20) + " | " +        # se usa c.tipo/nombre/etc para crear al cliente como objeto
                c.apellido.ljust(17) + " | " +
                str(c.telefono).ljust(17) + " | " +
                c.direccion.ljust(18) + " | " +
                c.email
            )
            listbox.insert(tk.END, linea)
    #esta funcion llama a mostrar_clientes
    def mostrar_todos():
        mostrar_clientes()
        
    #esta funcion permite llamar al formulario para agregar un nuevo cliente a la lista
    def mostrar_formulario():
        limpiar_campos()
        frame_formulario.grid()
        btn_guardar.grid()
        btn_cancelar.grid()
    #esta funcion permite ocultar el formulario cuando no esta en uso
    def ocultar_formulario():
        frame_formulario.grid_remove()
        btn_guardar.grid_remove()
        btn_cancelar.grid_remove()
        limpiar_campos()
    #esta funcion permite agregar y guardar un nuevo cliente en Json
    def guardar_cliente():
        global indice_modificacion

        nombre = entry_nombre.get()
        apellido = entry_apellido.get()
        telefono = entry_telefono.get()
        direccion = entry_direccion.get()
        email = entry_email.get()
        tipo = tipo_cliente_var.get()
        #aca se condiciona que deben contener el nombre y el email para guardar el cleinte de lo contarrio muestra error    
        if not nombre or not email:
            messagebox.showwarning("Error", "Nombre y Email son obligatorios")
            return
        #aca se valida que el dato ingresado en nombre no contenga numeros, de lo contrario indica error al usuario
        if not validar_nombre_apellido(nombre):
            messagebox.showwarning("Error", "El nombre no debe contener números")
            return
        #aca se valida que el dato ingresado en apellido no contenga numeros, de lo contrario indica error al usuario
        if not validar_nombre_apellido(apellido):
            messagebox.showwarning("Error", "El apellido no debe contener números")
            return
        #aca se valida que el dato ingresado en telefono no contenga letras, de lo contrario indica error al usuario
        if not validar_telefono(telefono):
            messagebox.showwarning("Error", "El teléfono solo debe contener números")
            return
        #aca se valida que el dato ingresado en email sea valido, de lo contrario indica error al usuario
        if not validar_email(email):
            messagebox.showwarning("Error", "Email no válido")
            return
        telefono = int(telefono) #convierte el dato telefono en numero entero

    #se crea el objeto de cada cliente
        if tipo == "Corporativo":
            cliente = ClienteCorporativo(nombre, apellido, telefono, direccion, email)
        elif tipo == "Premium":
            cliente = ClientePremium(nombre, apellido, telefono, direccion, email)
        else:
            cliente = ClienteRegular(nombre, apellido, telefono, direccion, email)  
        #este condicional nos sirve en el caso que se modifica la informacion de un cliente
        if indice_modificacion is not None:
            clientes[indice_modificacion] = cliente
            indice_modificacion = None
        #en caso que que se agregue un nuevo cliente.
        else:   
            clientes.append(cliente)  

    #en esta parte se guarda la informacion del cliente nuevo el archivo json
        guardar_en_json(clientes)
        mostrar_clientes()
        ocultar_formulario()

    #esta funcion permite eliminar un cliente
    def eliminar_cliente():
        seleccion = listbox.curselection()
        if not seleccion:
            messagebox.showwarning("Error", "Selecciona un cliente") #arroja error si no se ha seleccionado un cliente
            return
        #aca se muestra un ventana para que el usuario confirme la eliminacion del cliente
        confirmar = messagebox.askyesno(
            "Confirmar eliminación",
            "¿Estás seguro de que deseas eliminar este cliente?"
        )
        if not confirmar:
            return  # Si el usuario presiona NO, no se elimina nada

        clientes.pop(seleccion[0])  #se elimina el cliente
        guardar_en_json(clientes)   #se guarda el cambio en json
        mostrar_clientes()          #se actualiza la lista

    #esta funcion permite cargar en el formulario la informacion del cliente al seleccioanrlo   
    def cargar_cliente_seleccionado(event):
        seleccion = listbox.curselection()
        if not seleccion:
            return
        #al seleccionar un cliete de forma automatica se carga la informacion en el formulario
        cliente = clientes[seleccion[0]]
        tipo_cliente_var.set(cliente.tipo())
        entry_nombre.delete(0, tk.END)
        entry_nombre.insert(0, cliente.nombre)
        entry_apellido.delete(0, tk.END)
        entry_apellido.insert(0, cliente.apellido)
        entry_telefono.delete(0, tk.END)
        entry_telefono.insert(0, cliente.telefono)
        entry_direccion.delete(0, tk.END)
        entry_direccion.insert(0, cliente.direccion)
        entry_email.delete(0, tk.END)
        entry_email.insert(0, cliente.email)    

    #esta funcion permite mostrar el formulario y realizar la modificacion segun los parametros de la funcion anterior
    def preparar_modificacion():
        global indice_modificacion
        seleccion = listbox.curselection()
        if not seleccion:
            messagebox.showwarning("Error", "Selecciona un cliente")
            return
        indice_modificacion = seleccion[0]  #permite guardar la info del cliente editado
        cargar_cliente_seleccionado(None)
        mostrar_formulario()

    #esta funcion  permite realizar la busqueda de un cliente con .lower se convierte todo a minuscula para que no exista error en la busqueda
    def buscar_cliente():
        texto = entry_buscar.get().strip().lower()
        if not texto:
            mostrar_clientes()
            return
        resultado = []
        for c in clientes:      #se recorre la lista buscando lo solicitado
            if (
                texto in c.tipo().lower()
                or texto in c.nombre.lower()
                or texto in c.apellido.lower()
                or texto in str(c.telefono)
                or texto in c.direccion.lower()
                or texto in c.email.lower()
            ):
                resultado.append(c)
        mostrar_clientes(resultado)

    #esta funcion limpia el campo de busqueda
    def limpiar_campos():
        tipo_cliente_var.set("Corporativo") #esto deja el tipo corporativo como primera opcion
        entry_nombre.delete(0, tk.END)
        entry_apellido.delete(0, tk.END)
        entry_telefono.delete(0, tk.END)
        entry_direccion.delete(0, tk.END)
        entry_email.delete(0, tk.END)
    # ---------------- FRAMES ----------------
    frame_izq = tk.Frame(root, padx=10, pady=10)
    frame_izq.grid(row=0, column=0, sticky="n")

    frame_der = tk.Frame(root, padx=10, pady=10)
    frame_der.grid(row=0, column=1, sticky="n")

    # ---------------- BOTONES PRINCIPALES (IZQUIERDA) ----------------
    tk.Button(frame_izq, text="Mostrar todos", width=22, command=mostrar_todos).grid(row=1, column=0, pady=5)

    btn_agregar = tk.Button(frame_izq, text="Agregar cliente", width=22, command=mostrar_formulario)
    btn_modificar = tk.Button(frame_izq, text="Modificar cliente", width=22, command=preparar_modificacion)
    btn_eliminar = tk.Button(frame_izq, text="Eliminar cliente", width=22, command=eliminar_cliente)
    btn_agregar.grid(row=2, column=0, pady=5)
    btn_modificar.grid(row=3, column=0, pady=5)
    btn_eliminar.grid(row=4, column=0, pady=5)
    #control del rol de usuario para la vista de información
    if rol_actual == "visor":
            btn_agregar.config(state="disabled")
            btn_modificar.config(state="disabled")
            btn_eliminar.config(state="disabled")

    # ---------------- FORMULARIO OCULTO ----------------
    frame_formulario = tk.Frame(frame_izq) #ubicacion del formulario

    tk.Label(frame_formulario, text="Tipo Cliente").grid(row=0, column=0, sticky="w")
    #aca se despliega la lista de tipos de clientes para evitar error al ingresar un cliente nuevo
    tipo_cliente_var = tk.StringVar()
    combo_tipo = ttk.Combobox(frame_formulario, textvariable=tipo_cliente_var, state="readonly")
    combo_tipo['values'] = ("Corporativo", "Premium", "Regular")
    combo_tipo.grid(row=1, column=0, pady=2)
    combo_tipo.current(0)

    tk.Label(frame_formulario, text="Nombre").grid(row=2, column=0, sticky="w")
    entry_nombre = tk.Entry(frame_formulario, width=25)
    entry_nombre.grid(row=3, column=0, pady=2)

    tk.Label(frame_formulario, text="Apellido").grid(row=4, column=0, sticky="w")
    entry_apellido = tk.Entry(frame_formulario, width=25)
    entry_apellido.grid(row=5, column=0, pady=2)

    tk.Label(frame_formulario, text="Telefono").grid(row=6, column=0, sticky="w")
    entry_telefono = tk.Entry(frame_formulario, width=25)
    entry_telefono.grid(row=7, column=0, pady=2)

    tk.Label(frame_formulario, text="Direccion").grid(row=8, column=0, sticky="w")
    entry_direccion = tk.Entry(frame_formulario, width=25)
    entry_direccion.grid(row=9, column=0, pady=2)

    tk.Label(frame_formulario, text="Email").grid(row=10, column=0, sticky="w")
    entry_email = tk.Entry(frame_formulario, width=25)
    entry_email.grid(row=11, column=0, pady=2)

    btn_guardar = tk.Button(frame_izq, text="Guardar", width=22, command=guardar_cliente)
    btn_cancelar = tk.Button(frame_izq, text="Cancelar", width=22, command=ocultar_formulario)

    # ocultar formulario al inicio
    ocultar_formulario()

    #---------------BUSCADOR----------------------------
    frame_busqueda = tk.Frame(frame_der)
    frame_busqueda.pack(fill="x", pady=(0, 5))

    frame_busqueda.columnconfigure(0, weight=1)
    frame_busqueda.columnconfigure(1, weight=2)
    frame_busqueda.columnconfigure(2, weight=1)

    tk.Label(frame_busqueda, text="Buscar Cliente").grid(row=0, column=0, sticky="w")

    entry_buscar = tk.Entry(frame_busqueda, width=30)
    entry_buscar.grid(row=0, column=1, padx=10)

    tk.Button(frame_busqueda, text="Buscar", command=buscar_cliente)\
        .grid(row=0, column=2, sticky="e")

    # ---------------- LISTA (DERECHA) ----------------
    tk.Label(frame_der, text="Tipo_Cliente         | Nombre          | Apellido          | Telefono           | Direccion          | Email").pack(anchor="w")
    listbox = tk.Listbox(frame_der, width=95, height=20)
    listbox.pack()

    listbox.bind("<<ListboxSelect>>", cargar_cliente_seleccionado)

    mostrar_clientes()

    root.mainloop()
# ---------------- Ventana de login----------------
ventana_login = tk.Tk()
ventana_login.title("Login - Gestión de Clientes")
ventana_login.geometry("300x200")

tk.Label(ventana_login, text="Usuario").pack(pady=5)
entry_usuario = tk.Entry(ventana_login)
entry_usuario.pack()

tk.Label(ventana_login, text="Contraseña").pack(pady=5)
entry_password = tk.Entry(ventana_login, show="*")
entry_password.pack()

tk.Button(ventana_login, text="Ingresar", command=login).pack(pady=10)

ventana_login.mainloop()
