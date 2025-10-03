from django import forms
from .models import Appuntamento
from .models import Prenotazione , Cliente

class AppuntamentoForm(forms.ModelForm):
    class Meta:
        model = Appuntamento
        fields = ['cliente', 'data_ora', 'tipo_consulenza', 'note']
        widgets = {
            'data_ora': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'note': forms.Textarea(attrs={'rows': 3}),
        }

class PrenotazioneForm(forms.ModelForm):
    class Meta:
        model = Prenotazione
        fields = ['cliente', 'data_ora', 'note']
        widgets = {
            'data_ora': forms.DateTimeInput(attrs={'type': 'datetime-local', 'class': 'form-control'}),
            'cliente': forms.Select(attrs={'class': 'form-select'}),
            'note': forms.Textarea(attrs={'class': 'form-control', 'rows':3}),
        }

class ClienteForm(forms.ModelForm):
    class Meta:
        model = Cliente
        fields = ['nome', 'email', 'telefono', 'indirizzo']
        widgets = {
            'nome': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'telefono': forms.TextInput(attrs={'class': 'form-control'}),
            'indirizzo': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }