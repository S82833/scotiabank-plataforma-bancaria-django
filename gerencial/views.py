from decimal import Decimal
from django.contrib.auth.decorators import login_required
from django.db.models import Count, Sum
from django.shortcuts import render

from clientes.models import Cliente
from productos.models import SolicitudProducto
from operaciones.models import OperacionBancaria, Agencia
from seguridad.models import Auditoria

@login_required
def dashboard(request):
    total_ops = OperacionBancaria.objects.count()
    total_solicitudes = SolicitudProducto.objects.count()
    aprobadas = SolicitudProducto.objects.filter(
        estado=SolicitudProducto.Estado.APROBADO).count()
    pct_aprobadas = round((aprobadas / total_solicitudes) * 100) if total_solicitudes else 0

    desempeno = (Agencia.objects
                 .annotate(num_ops=Count('operaciones'),
                           monto=Sum('operaciones__monto'))
                 .order_by('-num_ops'))
    max_ops = max([a.num_ops for a in desempeno], default=0) or 1
    for a in desempeno:
        a.porcentaje = round((a.num_ops / max_ops) * 100)
        a.monto = a.monto or Decimal('0')

    Auditoria.registrar(request.user, 'Gerencial', 'Consultó el panel de reportes')

    contexto = {
        'total_clientes': Cliente.objects.count(),
        'total_operaciones': total_ops,
        'total_solicitudes': total_solicitudes,
        'pct_aprobadas': pct_aprobadas,
        'total_agencias': Agencia.objects.count(),
        'desempeno': desempeno,
    }
    return render(request, 'gerencial/dashboard.html', contexto)
