from django.contrib import admin
from .models import Preventivo, VocePreventivo

def marca_come_accettato(modeladmin, request, queryset):
    queryset.update(stato='accettato')
marca_come_accettato.short_description = "Marca come Accettato"

@admin.register(Preventivo)
class PreventivoAdmin(admin.ModelAdmin):
    list_display = ['id', 'cliente', 'data_creazione', 'stato', 'totale_stimato']
    list_filter = ['stato', 'data_creazione']
    actions = [marca_come_accettato]

@admin.register(VocePreventivo)
class VocePreventivoAdmin(admin.ModelAdmin):
    list_display = ['preventivo', 'prodotto', 'quantità', 'prezzo_unitario_finale']
    search_fields = ['prodotto__nome']
