from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView

urlpatterns = [
    path('admin/', admin.site.urls),

    path('seguridad/', include('seguridad.urls')),

    path('clientes/', include('clientes.urls')),

    path('productos/', include('productos.urls')),

    path('operaciones/', include('operaciones.urls')),

    path('gerencial/', include('gerencial.urls')),

    path('', RedirectView.as_view(pattern_name='gerencial:dashboard'), name='inicio'),
]
