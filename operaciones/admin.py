from django.contrib import admin
from .models import Agencia, OperacionBancaria, Comprobante

@admin.register(Agencia)
class AgenciaAdmin(admin.ModelAdmin):
    list_display = ('nombre_agencia', 'ubicacion', 'region')
    search_fields = ('nombre_agencia', 'region')

@admin.register(OperacionBancaria)
class OperacionAdmin(admin.ModelAdmin):
    list_display = ('id', 'tipo_operacion', 'cliente', 'monto', 'estado', 'agencia', 'fecha_hora')
    list_filter = ('tipo_operacion', 'estado', 'agencia', 'fecha_hora')
    search_fields = ('cliente__nombres', 'cliente__apellidos')

@admin.register(Comprobante)
class ComprobanteAdmin(admin.ModelAdmin):
    list_display = ('numero_comprobante', 'operacion', 'fecha_emision')
    search_fields = ('numero_comprobante',)
