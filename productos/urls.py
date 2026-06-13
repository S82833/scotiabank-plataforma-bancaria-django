from django.urls import path
from . import views

app_name = 'productos'

urlpatterns = [
    path('', views.solicitud_list, name='lista'),
    path('nueva/', views.solicitud_create, name='crear'),
    path('<int:pk>/evaluar/', views.solicitud_evaluar, name='evaluar'),
]
