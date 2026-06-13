from django.db import models
from clientes.models import Cliente

class Agencia(models.Model):
    nombre_agencia = models.CharField('Nombre de la agencia', max_length=100)
    ubicacion = models.CharField('Ubicación', max_length=150, blank=True)
    region = models.CharField('Región', max_length=80, blank=True)

    class Meta:
        verbose_name = 'Agencia'
        verbose_name_plural = 'Agencias'
        ordering = ['nombre_agencia']

    def __str__(self):
        return self.nombre_agencia

class OperacionBancaria(models.Model):

    class Tipo(models.TextChoices):
        DEPOSITO = 'DEPOSITO', 'Depósito'
        RETIRO = 'RETIRO', 'Retiro'
        TRANSFERENCIA = 'TRANSFERENCIA', 'Transferencia'
        PAGO = 'PAGO', 'Pago de servicio'

    class Estado(models.TextChoices):
        REGISTRADA = 'REGISTRADA', 'Registrada'
        ANULADA = 'ANULADA', 'Anulada'

    tipo_operacion = models.CharField('Tipo de operación', max_length=15, choices=Tipo.choices)
    monto = models.DecimalField('Monto (S/.)', max_digits=12, decimal_places=2)
    fecha_hora = models.DateTimeField('Fecha y hora', auto_now_add=True)
    estado = models.CharField('Estado', max_length=12, choices=Estado.choices, default=Estado.REGISTRADA)
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE,
                                related_name='operaciones', verbose_name='Cliente')
    agencia = models.ForeignKey(Agencia, on_delete=models.SET_NULL, null=True, blank=True,
                                related_name='operaciones', verbose_name='Agencia')

    class Meta:
        verbose_name = 'Operación bancaria'
        verbose_name_plural = 'Operaciones bancarias'
        ordering = ['-fecha_hora']

    def __str__(self):
        return f'{self.get_tipo_operacion_display()} S/.{self.monto} - {self.cliente}'

class Comprobante(models.Model):
    numero_comprobante = models.CharField('Número de comprobante', max_length=20, unique=True)
    fecha_emision = models.DateTimeField('Fecha de emisión', auto_now_add=True)
    operacion = models.OneToOneField(OperacionBancaria, on_delete=models.CASCADE,
                                     related_name='comprobante', verbose_name='Operación')

    class Meta:
        verbose_name = 'Comprobante'
        verbose_name_plural = 'Comprobantes'
        ordering = ['-fecha_emision']

    def __str__(self):
        return self.numero_comprobante
