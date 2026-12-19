from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name= 'home'),
    path('cliente/<str:nome_cliente>/', views.textos_por_clientes, name='detalhe_cliente'),
]

