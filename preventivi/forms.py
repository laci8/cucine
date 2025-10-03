from django import forms
from django.forms.models import inlineformset_factory
from .models import Preventivo, VocePreventivo

class PreventivoForm(forms.ModelForm):
    class Meta:
        model = Preventivo
        fields = ['cliente', 'stato']
        widgets = {
            'stato': forms.Select(attrs={'class': 'form-select'}),
            'cliente': forms.Select(attrs={'class': 'form-select'}),
        }

# Inline formset per le voci legate a un preventivo
VocePreventivoFormSet = inlineformset_factory(
    Preventivo,
    VocePreventivo,
    fields=['prodotto', 'quantità', 'prezzo_unitario_finale'],
    extra=1,
    can_delete=True,
    widgets={
        'prodotto': forms.Select(attrs={'class': 'form-select'}),
        'quantità': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
        'prezzo_unitario_finale': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
    }
)
