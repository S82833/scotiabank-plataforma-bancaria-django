from django.conf import settings
from django.db import models
from clientes.models import Cliente

class SolicitudProducto(models.Model):

    class Tipo(models.TextChoices):
        PRESTAMO = 'PRESTAMO', 'Préstamo'
        TARJETA = 'TARJETA', 'Tarjeta de crédito'

    class Estado(models.TextChoices):
        PENDIENTE = 'PENDIENTE', 'Pendiente'
        APROBADO = 'APROBADO', 'Aprobado'
        RECHAZADO = 'RECHAZADO', 'Rechazado'

    tipo_producto = models.CharField('Tipo de producto', max_length=10, choices=Tipo.choices)
    monto_solicitado = models.DecimalField('Monto solicitado (S/.)', max_digits=12, decimal_places=2)
    plazo_meses = models.PositiveIntegerField('Plazo (meses)', default=12)
    motivo = models.CharField('Motivo / Observaciones', max_length=255, blank=True)
    fecha_solicitud = models.DateTimeField('Fecha de solicitud', auto_now_add=True)
    estado = models.CharField('Estado', max_length=10, choices=Estado.choices, default=Estado.PENDIENTE)
    resultado_evaluacion = models.CharField('Resultado de la evaluación', max_length=255, blank=True)
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE,
                                related_name='solicitudes', verbose_name='Cliente')
    analista = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL,
                                 null=True, blank=True, related_name='solicitudes_evaluadas',
                                 verbose_name='Analista que evaluó')

    class Meta:
        verbose_name = 'Solicitud de producto'
        verbose_name_plural = 'Solicitudes de productos'
        ordering = ['-fecha_solicitud']

    def __str__(self):
        return f'{self.get_tipo_producto_display()} S/.{self.monto_solicitado} - {self.cliente}'

    def evaluar(self, analista=None):
        ingreso = self.cliente.ingreso_mensual or 0
        capacidad = ingreso * 12
        if self.cliente.activo and capacidad >= self.monto_solicitado:
            self.estado = self.Estado.APROBADO
            self.resultado_evaluacion = (
                f'Aprobado: capacidad estimada S/.{capacidad:.2f} cubre el monto solicitado.'
            )
        else:
            self.estado = self.Estado.RECHAZADO
            self.resultado_evaluacion = (
                f'Rechazado: capacidad estimada S/.{capacidad:.2f} insuficiente para el monto solicitado.'
            )
        self.analista = analista
        self.save()
        return self.estado
