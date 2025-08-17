from django.urls import path
from . import views
from .views import ReservaListCreateView, ReservaRetrieveUpdateDestroyView

urlpatterns = [
    path('', views.reservas, name='reservas'),
    path('nueva_reserva/', views.nueva_reserva, name='nueva_reserva'),
    path('editar_reserva/<int:id>/', views.editar_reserva, name='editar_reserva'),
    path('eliminar_reserva/<int:id>/', views.eliminar_reserva, name='eliminar_reserva'),
    path('api/reservas/', ReservaListCreateView.as_view(), name='reserva-list-create'),
    path('api/reservas/<int:pk>/', ReservaRetrieveUpdateDestroyView.as_view(), name='reserva-detail'),
]
