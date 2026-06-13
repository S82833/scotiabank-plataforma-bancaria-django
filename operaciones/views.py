from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404

from seguridad.models import Auditoria
from .models import OperacionBancaria, Comprobante
from .forms import OperacionForm
from .services import registrar_operacion_con_comprobante

@login_required
def operacion_list(request):
    operaciones = OperacionBancaria.objects.select_related('cliente', 'agencia', 'comprobante')
    return render(request, 'operaciones/lista.html', {'operaciones': operaciones})

@login_required
def operacion_create(request):
    form = OperacionForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        operacion = form.save(commit=False)
        comprobante = registrar_operacion_con_comprobante(operacion)
        Auditoria.registrar(request.user, 'Operaciones',
                            f'Registró operación #{operacion.pk} y emitió {comprobante.numero_comprobante}')
        messages.success(request, f'Operación registrada. Comprobante {comprobante.numero_comprobante}.')
        return redirect('operaciones:lista')
    return render(request, 'operaciones/form.html', {'form': form})

@login_required
def comprobante_detail(request, pk):
    comprobante = get_object_or_404(Comprobante.objects.select_related('operacion__cliente'), pk=pk)
    return render(request, 'operaciones/comprobante.html', {'c': comprobante})
