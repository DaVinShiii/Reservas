# admin.py
from django.contrib import admin
from .models import Reserva

class ReservaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'cantidad_personas', 'fecha_reserva', 'hora_reserva', 'telefono', 'estado')
    list_filter = ('estado', 'fecha_reserva')
    
admin.site.register(Reserva, ReservaAdmin)
