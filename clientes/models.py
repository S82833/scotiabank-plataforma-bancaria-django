from django.conf import settings
from django.db import models
from seguridad.models import Perfil

class Cliente(models.Model):
    nombres = models.CharField('Nombres', max_length=80)
    apellidos = models.CharField('Apellidos', max_length=80)
    documento_identidad = models.CharField('Documento de identidad', max_length=20, unique=True)
    correo = models.EmailField('Correo electrónico', blank=True)
    telefono = models.CharField('Teléfono', max_length=20, blank=True)
    direccion = models.CharField('Dirección', max_length=150, blank=True)
    ingreso_mensual = models.DecimalField('Ingreso mensual (S/.)', max_digits=12,
                                           decimal_places=2, default=0)
    perfil = models.ForeignKey(Perfil, on_delete=models.SET_NULL, null=True, blank=True,
                               verbose_name='Perfil de acceso')
    usuario = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL,
                                null=True, blank=True, related_name='clientes_registrados',
                                verbose_name='Registrado por')
    fecha_registro = models.DateTimeField('Fecha de registro', auto_now_add=True)
    activo = models.BooleanField('Activo', default=True)

    class Meta:
        verbose_name = 'Cliente'
        verbose_name_plural = 'Clientes'
        ordering = ['apellidos', 'nombres']

    def __str__(self):
        return f'{self.apellidos}, {self.nombres} ({self.documento_identidad})'

    @property
    def nombre_completo(self):
        return f'{self.nombres} {self.apellidos}'
