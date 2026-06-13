from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.shortcuts import render, redirect

from .forms import LoginForm
from .models import Auditoria

def _client_ip(request):
    xff = request.META.get('HTTP_X_FORWARDED_FOR')
    return xff.split(',')[0].strip() if xff else request.META.get('REMOTE_ADDR')

def login_view(request):
    if request.user.is_authenticated:
        return redirect('gerencial:dashboard')
    form = LoginForm(request, data=request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.get_user()
        login(request, user)
        Auditoria.registrar(user, 'Seguridad', 'Inicio de sesión', _client_ip(request))
        messages.success(request, f'Bienvenido(a), {user.get_username()}.')
        return redirect('gerencial:dashboard')
    return render(request, 'seguridad/login.html', {'form': form})

def logout_view(request):
    if request.user.is_authenticated:
        Auditoria.registrar(request.user, 'Seguridad', 'Cierre de sesión', _client_ip(request))
    logout(request)
    messages.info(request, 'Has cerrado sesión correctamente.')
    return redirect('seguridad:login')

@login_required
def auditoria_list(request):
    registros = Auditoria.objects.select_related('usuario')[:200]
    return render(request, 'seguridad/auditoria.html', {'registros': registros})
