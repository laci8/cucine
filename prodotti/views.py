from django.shortcuts import render, get_object_or_404
from .models import Prodotto, Categoria

def catalogo_prodotti(request):
    categoria_slug = request.GET.get('categoria')
    prodotti = Prodotto.objects.filter(disponibile=True)
    if categoria_slug:
        prodotti = prodotti.filter(categoria__slug=categoria_slug)
    categorie = Categoria.objects.all()
    return render(request, 'prodotti/catalogo.html', {'prodotti': prodotti, 'categorie': categorie})

def dettaglio_prodotto(request, slug):
    prodotto = get_object_or_404(Prodotto, slug=slug)
    immagini = prodotto.immagini.all()
    return render(request, 'prodotti/dettaglio.html', {'prodotto': prodotto, 'immagini': immagini})
