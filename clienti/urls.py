from django.urls import path
from . import views

app_name = 'clienti'

urlpatterns = [
    path('', views.lista_clienti, name='lista'),
    path('cliente/<int:pk>/', views.dettaglio_cliente, name='dettaglio'),
    path('cliente/nuovo/', views.crea_modifica_cliente, name='nuovo'),
    path('cliente/modifica/<int:pk>/', views.crea_modifica_cliente, name='modifica'),
    path('prenota/', views.prenota_appuntamento, name='prenota_appuntamento'),
    path('successo/', views.successo_view, name='appuntamento_successo'),  # creare view semplice di conferma
]
