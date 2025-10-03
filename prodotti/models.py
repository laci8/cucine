from django.db import models
from django.utils.text import slugify

class Categoria(models.Model):
    nome = models.CharField(max_length=100)
    slug = models.SlugField(max_length=100, unique=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.nome)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.nome


class Prodotto(models.Model):
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE, related_name='prodotti')
    nome = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, max_length=200)
    descrizione = models.TextField(blank=True)
    prezzo_base = models.DecimalField(max_digits=10, decimal_places=2)
    disponibile = models.BooleanField(default=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.nome)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.nome


class ImmagineProdotto(models.Model):
    prodotto = models.ForeignKey(Prodotto, on_delete=models.CASCADE, related_name='immagini')
    file_immagine = models.ImageField(upload_to='prodotti/')
    alt_text = models.CharField(max_length=200, blank=True)

    def __str__(self):
        return f"Immagine di {self.prodotto.nome}"
