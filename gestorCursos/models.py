from django.db import models

class Curso(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()
    fecha_inicio = models.DateField()
    fecha_termino = models.DateField()

    def __str__(self):
        return self.nombre


class Alumno(models.Model):
    nombre = models.CharField(max_length=100)
    rut = models.CharField(max_length=12)
    curso = models.ForeignKey(Curso, related_name="alumnos", on_delete=models.CASCADE)

    def __str__(self):
        return self.nombre