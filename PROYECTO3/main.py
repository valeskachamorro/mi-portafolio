#Se importa la informacion desde los archivos necesarios para funcionar
import Datos_basicos
import Funciones_utiles 
import Validaciones
import Gestion_de_datos

#Se llama al login para validar las credenciales de acceso
Validaciones.login()

#Se llama a la funcion mostar_info
Funciones_utiles.mostrar_info()

#Se presenta un menu para elegir la accion a realizar
Gestion_de_datos.Menu()

