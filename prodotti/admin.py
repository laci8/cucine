from django.contrib import admin
from .models import Categoria, Prodotto, ImmagineProdotto

@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    prepopulated_fields = {"slug": ("nome",)}
    list_display = ['nome', 'slug']

@admin.register(Prodotto)
class ProdottoAdmin(admin.ModelAdmin):
    prepopulated_fields = {"slug": ("nome",)}
    list_display = ['nome', 'categoria', 'prezzo_base', 'disponibile']
    list_filter = ['categoria', 'disponibile']
    search_fields = ['nome', 'descrizione']

@admin.register(ImmagineProdotto)
class ImmagineProdottoAdmin(admin.ModelAdmin):
    list_display = ['prodotto', 'alt_text']
