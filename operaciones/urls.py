from django.urls import path
from . import views

app_name = 'operaciones'

urlpatterns = [
    path('', views.operacion_list, name='lista'),
    path('nueva/', views.operacion_create, name='crear'),
    path('comprobante/<int:pk>/', views.comprobante_detail, name='comprobante'),
]
