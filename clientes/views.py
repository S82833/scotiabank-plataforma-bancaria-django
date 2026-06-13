from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404

from seguridad.models import Auditoria
from operaciones.models import OperacionBancaria
from .models import Cliente
from .forms import ClienteForm

@login_required
def cliente_list(request):
    q = request.GET.get('q', '').strip()
    clientes = Cliente.objects.all()
    if q:
        clientes = clientes.filter(documento_identidad__icontains=q) | \
                   clientes.filter(apellidos__icontains=q) | \
                   clientes.filter(nombres__icontains=q)
    return render(request, 'clientes/lista.html', {'clientes': clientes, 'q': q})

@login_required
def cliente_create(request):
    form = ClienteForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        cliente = form.save(commit=False)
        cliente.usuario = request.user
        cliente.save()
        Auditoria.registrar(request.user, 'Clientes', f'Registró al cliente {cliente.documento_identidad}')
        messages.success(request, 'Cliente registrado correctamente.')
        return redirect('clientes:lista')
    return render(request, 'clientes/form.html', {'form': form, 'titulo': 'Registro de Cliente'})

@login_required
def cliente_update(request, pk):
    cliente = get_object_or_404(Cliente, pk=pk)
    form = ClienteForm(request.POST or None, instance=cliente)
    if request.method == 'POST' and form.is_valid():
        form.save()
        Auditoria.registrar(request.user, 'Clientes', f'Actualizó al cliente {cliente.documento_identidad}')
        messages.success(request, 'Cliente actualizado correctamente.')
        return redirect('clientes:lista')
    return render(request, 'clientes/form.html',
                  {'form': form, 'titulo': 'Actualizar Cliente', 'cliente': cliente})

@login_required
def cliente_historial(request, pk):
    cliente = get_object_or_404(Cliente, pk=pk)
    operaciones = OperacionBancaria.objects.filter(cliente=cliente).select_related('agencia')
    return render(request, 'clientes/historial.html',
                  {'cliente': cliente, 'operaciones': operaciones})
