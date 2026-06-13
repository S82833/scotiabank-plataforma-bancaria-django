from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404

from seguridad.models import Auditoria
from .models import SolicitudProducto
from .forms import SolicitudProductoForm

@login_required
def solicitud_list(request):
    solicitudes = SolicitudProducto.objects.select_related('cliente', 'analista')
    return render(request, 'productos/lista.html', {'solicitudes': solicitudes})

@login_required
def solicitud_create(request):
    form = SolicitudProductoForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        solicitud = form.save()
        Auditoria.registrar(request.user, 'Productos',
                            f'Registró solicitud #{solicitud.pk} ({solicitud.get_tipo_producto_display()})')
        messages.success(request, 'Solicitud registrada correctamente.')
        return redirect('productos:lista')
    return render(request, 'productos/form.html', {'form': form})

@login_required
def solicitud_evaluar(request, pk):
    solicitud = get_object_or_404(SolicitudProducto, pk=pk)
    if request.method == 'POST':
        estado = solicitud.evaluar(analista=request.user)
        Auditoria.registrar(request.user, 'Productos',
                            f'Evaluó solicitud #{solicitud.pk}: {estado}')
        messages.success(request, f'Solicitud evaluada: {solicitud.get_estado_display()}.')
        return redirect('productos:lista')
    return render(request, 'productos/evaluar.html', {'solicitud': solicitud})
