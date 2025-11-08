from django.db import models
from django.contrib.auth.models import User

class Evento(models.Model):
    titulo = models.CharField(max_length=200)
    descripcion = models.TextField()
    fecha = models.DateField()
    ubicacion = models.CharField(max_length=200)
    creado_por = models.ForeignKey(User, on_delete=models.CASCADE, related_name='eventos')

    def __str__(self):
        return self.titulo
