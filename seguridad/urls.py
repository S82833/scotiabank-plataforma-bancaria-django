from django.urls import path
from . import views

app_name = 'seguridad'

urlpatterns = [
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('auditoria/', views.auditoria_list, name='auditoria'),
]
