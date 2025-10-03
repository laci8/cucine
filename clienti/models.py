from django.db import models

class Cliente(models.Model):
    nome = models.CharField(max_length=100)
    cognome = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    telefono = models.CharField(max_length=20)
    indirizzo = models.TextField(blank=True, null=True)


    def __str__(self):
        return f"{self.nome} {self.cognome}"


class Appuntamento(models.Model):
    TIPO_CONSULENZA_CHOICES = [
        ('consulenza', 'Consulenza'),
        ('rilievo', 'Rilievo Misure'),
    ]

    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE, related_name='appuntamenti')
    data_ora = models.DateTimeField()
    tipo_consulenza = models.CharField(max_length=20, choices=TIPO_CONSULENZA_CHOICES)
    note = models.TextField(blank=True)

    def __str__(self):
        return f"Appuntamento {self.cliente} - {self.data_ora}"

class Prenotazione(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE, related_name='prenotazioni')
    data_ora = models.DateTimeField()
    note = models.TextField(blank=True)
    confermata = models.BooleanField(default=False)

    def __str__(self):
        return f"Prenotazione {self.cliente.nome} il {self.data_ora.strftime('%d/%m/%Y %H:%M')}"