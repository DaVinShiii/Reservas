from django.contrib import admin
from django.urls import path, include
from reservasAPP.views import index

urlpatterns = [
    path('admin/', admin.site.urls),                   # Solo una vez, sin name
    path('', index, name='index'),                     # Landing page
    path('reservas/', include('reservasAPP.urls')),    # Rutas específicas para reservas
]
