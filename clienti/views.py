from django.shortcuts import get_object_or_404, render, redirect
from .forms import AppuntamentoForm , ClienteForm, PrenotazioneForm 
from .models import Appuntamento , Prenotazione , Cliente

def prenota_appuntamento(request):
    if request.method == 'POST':
        form = AppuntamentoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('clienti:appuntamento_successo')
    else:
        form = AppuntamentoForm()
    return render(request, 'clienti/prenota_appuntamento.html', {'form': form})

def successo_view(request):
    return render(request, 'clienti/successo.html')

def lista_clienti(request):
    clienti = Cliente.objects.all()
    return render(request, 'clienti/lista_clienti.html', {'clienti': clienti})

def dettaglio_cliente(request, pk):
    cliente = get_object_or_404(Cliente, pk=pk)
    return render(request, 'clienti/dettaglio_cliente.html', {'cliente': cliente})

def crea_modifica_cliente(request, pk=None):
    if pk:
        cliente = get_object_or_404(Cliente, pk=pk)
    else:
        cliente = Cliente()
    if request.method == "POST":
        form = ClienteForm(request.POST, instance=cliente)
        if form.is_valid():
            form.save()
            return redirect('clienti:lista')
    else:
        form = ClienteForm(instance=cliente)
    return render(request, 'clienti/form_cliente.html', {'form': form})

