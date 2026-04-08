from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save 
from django.dispatch import receiver    

# modelo de los servicios que se ofrecen en el portal
class Servicio(models.Model):
    titulo = models.CharField
    descripcion = models.TextField

    def __str__(self):
        return self.titulo

#modelo asociado a la base de datos de los clientes que se registran en el portal
class Cliente(models.Model):
    nombre = models.CharField(max_length=100)
    correo_electronico = models.EmailField(unique=True)
    consulta = models.TextField()

    def __str__(self):
        return self.nombre
    
