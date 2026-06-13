from django.contrib import admin
from .models import SolicitudProducto

@admin.register(SolicitudProducto)
class SolicitudProductoAdmin(admin.ModelAdmin):
    list_display = ('id', 'tipo_producto', 'cliente', 'monto_solicitado',
                    'estado', 'fecha_solicitud', 'analista')
    list_filter = ('tipo_producto', 'estado', 'fecha_solicitud')
    search_fields = ('cliente__nombres', 'cliente__apellidos', 'cliente__documento_identidad')
