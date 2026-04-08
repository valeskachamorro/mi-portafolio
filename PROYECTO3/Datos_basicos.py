#Se identifican los ususarios con acceso al sistema y su rol
roles = ("Admin","Usuario","Invitado")
usuarios= [
    {
        "usuario":"Admin",
        "password":12345,
        "email":"admin@emil.cl",
        "rol":roles[0]
    },
    {
        "usuario":"Vale",
        "password":24680,
        "email":"vale@emil.cl",
        "rol":roles[1]
    },
    {
        "usuario":"Invitado",
        "password":11111,
        "email":"invitado@emil.cl",
        "rol":roles[2]
    }
]

#Se indica la cantidad de intentos que tien el usuario para acceder
intento = 3

#Se crea la informacion de los productos
productos = {
    "P001":{
        "nombre": "Clavos",
        "precio": 500,
        "stock" : 100
        },

    "P002":{
        "nombre": "Martillo",
        "precio": 8000,
        "stock" : 20
        },

    "P003":{
        "nombre": "Tarugos",
        "precio": 400,
        "stock" : 250
        }
}

#Se crea un set para no exista duplicidad en el nombre de los porductos. lower() permite leer todo en minuscula para que exista duplicidad en caso que se use mayuscula
nombres_productos = {datos["nombre"].lower() for datos in productos.values()}


