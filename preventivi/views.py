import io
from django.http import FileResponse
from reportlab.pdfgen import canvas
from django.shortcuts import get_object_or_404, redirect, render

from .forms import PreventivoForm, VocePreventivoFormSet

from .models import Preventivo


def genera_pdf_reportlab(request, pk):
    preventivo = get_object_or_404(Preventivo, pk=pk)

    buffer = io.BytesIO()
    p = canvas.Canvas(buffer)

    # Titolo
    p.setFont("Helvetica-Bold", 16)
    p.drawString(200, 800, f"Preventivo #{preventivo.id}")

    # Cliente e info
    p.setFont("Helvetica", 12)
    p.drawString(50, 770, f"Cliente: {preventivo.cliente}")
    p.drawString(50, 750, f"Data Creazione: {preventivo.data_creazione.strftime('%d/%m/%Y %H:%M')}")
    p.drawString(50, 730, f"Stato: {preventivo.get_stato_display()}")

    # Intestazione voci
    p.drawString(50, 700, "Prodotto")
    p.drawString(300, 700, "Quantità")
    p.drawString(400, 700, "Prezzo Unitario")
    p.drawString(520, 700, "Totale")

    y = 680
    for voce in preventivo.voci.all():
        p.drawString(50, y, voce.prodotto.nome)
        p.drawString(300, y, str(voce.quantità))
        p.drawString(400, y, f"€ {voce.prezzo_unitario_finale}")
        totale_voce = voce.quantità * voce.prezzo_unitario_finale
        p.drawString(520, y, f"€ {totale_voce}")
        y -= 20

    p.drawString(50, y-20, f"Totale stimato: € {preventivo.totale_stimato}")

    p.showPage()
    p.save()

    buffer.seek(0)
    return FileResponse(buffer, as_attachment=True, filename=f'Preventivo-{preventivo.id}.pdf')

def index(request):
    preventivi = Preventivo.objects.all().order_by('-data_creazione')
    return render(request, 'preventivi/index.html', {'preventivi': preventivi})

def dettaglio_preventivo(request, pk):
    preventivo = get_object_or_404(Preventivo, pk=pk)
    return render(request, 'preventivi/dettaglio.html', {'preventivo': preventivo})

def crea_modifica_preventivo(request, pk=None):
    if pk:
        preventivo = get_object_or_404(Preventivo, pk=pk)
    else:
        preventivo = Preventivo()

    if request.method == 'POST':
        form = PreventivoForm(request.POST, instance=preventivo)
        formset = VocePreventivoFormSet(request.POST, instance=preventivo)
        if form.is_valid() and formset.is_valid():
            preventivo = form.save()
            formset.instance = preventivo
            formset.save()
            return redirect('preventivi:dettaglio', pk=preventivo.pk)
    else:
        form = PreventivoForm(instance=preventivo)
        formset = VocePreventivoFormSet(instance=preventivo)

    return render(request, 'preventivi/form_preventivo.html', {'form': form, 'formset': formset})