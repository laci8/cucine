from django.urls import path
from . import views

app_name = 'preventivi'

urlpatterns = [
    path('', views.index, name='index'),
    path('<int:pk>/', views.dettaglio_preventivo, name='dettaglio'),
    path('pdf_reportlab/', views.genera_pdf_reportlab, name='pdf_reportlab'),
    path('modifica/<int:pk>/', views.crea_modifica_preventivo, name='modifica'),
    path('nuovo/', views.crea_modifica_preventivo, name='nuovo'),
    


]
