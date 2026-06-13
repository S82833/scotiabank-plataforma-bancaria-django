from django.db import transaction
from .models import Comprobante

def _siguiente_numero():
    ultimo = Comprobante.objects.order_by('-id').first()
    n = (ultimo.id + 1) if ultimo else 1
    return f'E001-{n:08d}'

@transaction.atomic
def registrar_operacion_con_comprobante(operacion):
    operacion.save()
    comprobante = Comprobante.objects.create(
        numero_comprobante=_siguiente_numero(),
        operacion=operacion,
    )
    return comprobante
