from django.contrib import admin
from .models import Perfil, Auditoria

@admin.register(Perfil)
class PerfilAdmin(admin.ModelAdmin):
    list_display = ('nombre_perfil', 'privilegios')
    search_fields = ('nombre_perfil',)

@admin.register(Auditoria)
class AuditoriaAdmin(admin.ModelAdmin):
    list_display = ('fecha_hora', 'modulo', 'accion', 'usuario', 'ip_origen')
    list_filter = ('modulo', 'fecha_hora')
    search_fields = ('accion', 'modulo')
    readonly_fields = ('fecha_hora',)
