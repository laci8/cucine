from django.urls import path
from . import views

app_name = 'prodotti'   # questo definisce il namespace

urlpatterns = [
    path('', views.catalogo_prodotti, name='catalogo_prodotti'),
    path('prodotto/<slug:slug>/', views.dettaglio_prodotto, name='dettaglio_prodotto'),
]
