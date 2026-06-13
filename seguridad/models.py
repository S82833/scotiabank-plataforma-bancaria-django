from django.conf import settings
from django.db import models

class Perfil(models.Model):
    nombre_perfil = models.CharField('Nombre del perfil', max_length=60, unique=True)
    privilegios = models.CharField(
        'Privilegios', max_length=255, blank=True,
        help_text='Privilegios separados por coma (ej.: clientes.ver, productos.evaluar).'
    )

    class Meta:
        verbose_name = 'Perfil'
        verbose_name_plural = 'Perfiles'
        ordering = ['nombre_perfil']

    def __str__(self):
        return self.nombre_perfil

class Auditoria(models.Model):
    accion = models.CharField('Acción', max_length=120)
    modulo = models.CharField('Módulo', max_length=60)
    fecha_hora = models.DateTimeField('Fecha y hora', auto_now_add=True)
    ip_origen = models.GenericIPAddressField('IP de origen', null=True, blank=True)
    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.SET_NULL,
        null=True, blank=True, related_name='eventos_auditoria',
        verbose_name='Usuario'
    )

    class Meta:
        verbose_name = 'Registro de auditoría'
        verbose_name_plural = 'Auditoría'
        ordering = ['-fecha_hora']

    def __str__(self):
        return f'[{self.fecha_hora:%d/%m/%Y %H:%M}] {self.modulo} | {self.accion}'

    @classmethod
    def registrar(cls, usuario, modulo, accion, ip=None):
        return cls.objects.create(
            usuario=usuario if getattr(usuario, 'is_authenticated', False) else None,
            modulo=modulo, accion=accion, ip_origen=ip,
        )
