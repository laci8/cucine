from django.db import models
from prodotti.models import Prodotto
from clienti.models import Cliente

class Preventivo(models.Model):
    STATO_CHOICES = [
        ('bozza', 'Bozza'),
        ('inviato', 'Inviato'),
        ('accettato', 'Accettato'),
    ]

    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE, related_name='preventivi')
    data_creazione = models.DateTimeField(auto_now_add=True)
    stato = models.CharField(max_length=10, choices=STATO_CHOICES, default='bozza')
    totale_stimato = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    def ricalcola_totale(self):
        totale = sum([voce.quantità * voce.prezzo_unitario_finale for voce in self.voci.all()])
        self.totale_stimato = totale
        self.save(update_fields=['totale_stimato'])

    def __str__(self):
        return f"Preventivo {self.id} - {self.cliente}"


class VocePreventivo(models.Model):
    preventivo = models.ForeignKey(Preventivo, on_delete=models.CASCADE, related_name='voci')
    prodotto = models.ForeignKey(Prodotto, on_delete=models.PROTECT)
    quantità = models.PositiveIntegerField(default=1)
    prezzo_unitario_finale = models.DecimalField(max_digits=10, decimal_places=2)

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        self.preventivo.ricalcola_totale()

    def __str__(self):
        return f"{self.quantità}x {self.prodotto.nome}"

class DocumentoPreventivo(models.Model):
    preventivo = models.ForeignKey(Preventivo, on_delete=models.CASCADE, related_name='documenti')
    file_documento = models.FileField(upload_to='preventivi/')
    data_caricamento = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Documento per Preventivo {self.preventivo.id}"
    class Meta:
        verbose_name = "Documento Preventivo"
        verbose_name_plural = "Documenti Preventivo"


   