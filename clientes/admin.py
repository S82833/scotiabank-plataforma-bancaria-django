from django.contrib import admin
from .models import Cliente

@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ('documento_identidad', 'apellidos', 'nombres', 'correo',
                    'ingreso_mensual', 'activo', 'fecha_registro')
    list_filter = ('activo', 'fecha_registro')
    search_fields = ('documento_identidad', 'nombres', 'apellidos', 'correo')
