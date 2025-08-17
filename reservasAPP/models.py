# modelos.py
from django.db import models
from django.core.exceptions import ValidationError

# Función validadora personalizada
def validar_maximo_personas(value):
    if value < 1:
        raise ValidationError('El número mínimo de personas es 1.')
    if value > 15:
        raise ValidationError('El número máximo de personas es 15.')


class Reserva(models.Model):
    nombre = models.CharField(max_length=100)
    cantidad_personas = models.IntegerField(validators=[validar_maximo_personas])  # Agregar el validador
    fecha_reserva = models.DateField()
    hora_reserva = models.TimeField()
    telefono = models.CharField(max_length=15)
    estado = models.CharField(max_length=20, choices=[('confirmado', 'Confirmado'), ('pendiente', 'Pendiente')])

    def __str__(self):
        return self.nombre
