# reservasAPP/views.py
from django.shortcuts import render, redirect, get_object_or_404
from .forms import ReservaForm  
from .models import Reserva
from django.contrib import messages
from rest_framework import generics
from .serializers import ReservaSerializer
from django.http import JsonResponse

def empleadoView(request):
    emp = {
        'id': 123456,
        'nombre': 'Juan Perez',
        'teléfono': '',
        'fecha de reserva': 1000
    }
    return JsonResponse(emp)




























#----------------------------------------------------------------------------------------#
# Vista para la página de inicio
def index(request):
    return render(request, 'index.html')

def reservas(request):
    reservas = Reserva.objects.all()
    return render(request, 'reservas.html', {'reservas': reservas})

# Crear una nueva reserva
def nueva_reserva(request):
    if request.method == 'POST':
        form = ReservaForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Reserva creada con éxito.')
            return redirect('reservas')
    else:
        form = ReservaForm()
    return render(request, 'nueva_reserva.html', {'form': form})

# Editar una reserva existente
def editar_reserva(request, id):
    reserva = get_object_or_404(Reserva, id=id)
    if request.method == 'POST':
        form = ReservaForm(request.POST, instance=reserva)
        if form.is_valid():
            form.save()
            messages.success(request, 'Reserva actualizada con éxito.')
            return redirect('reservas')
    else:
        form = ReservaForm(instance=reserva)
    return render(request, 'nueva_reserva.html', {'form': form})  # Reutiliza el template de nueva reserva

# Eliminar una reserva existente
def eliminar_reserva(request, id):
    reserva = get_object_or_404(Reserva, id=id)
    reserva.delete()
    messages.success(request, 'Reserva eliminada con éxito.')
    return redirect('reservas')

# Listar y crear reservas
class ReservaListCreateView(generics.ListCreateAPIView):
    queryset = Reserva.objects.all().order_by('fecha_reserva')  # Ordenar por fecha de reserva
    serializer_class = ReservaSerializer

# Buscar, actualizar y eliminar una reserva específica
class ReservaRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Reserva.objects.all()
    serializer_class = ReservaSerializer



