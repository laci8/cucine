from django.contrib import admin
from .models import Cliente, Appuntamento

@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ['nome', 'cognome', 'email', 'telefono']
    search_fields = ['nome', 'cognome', 'email']

@admin.register(Appuntamento)
class AppuntamentoAdmin(admin.ModelAdmin):
    list_display = ['cliente', 'data_ora', 'tipo_consulenza']
    list_filter = ['tipo_consulenza', 'data_ora']
    search_fields = ['cliente__nome', 'cliente__cognome', 'note']
